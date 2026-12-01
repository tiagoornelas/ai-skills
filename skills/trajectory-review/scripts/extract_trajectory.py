#!/usr/bin/env python3
"""Extract normalized trajectory telemetry and bounded slices from agent transcripts.

Supports Claude Code, Codex, Antigravity CLI, and generic JSONL transcripts
(including Cursor JSONL) using Python 3 standard library only.
"""

from __future__ import annotations

import argparse
import collections
import dataclasses
import datetime
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

COMPACTION_MARKERS = (
    "this session is being continued from a previous conversation",
    "ran out of context",
    "context compacted",
    "conversation compacted",
)

SUBAGENT_TOOL_NAMES = {
    "agent",
    "task",
    "invoke_subagent",
    "spawn_agent",
    "subagent",
}

SECRET_PATTERNS = (
    re.compile(r"(Bearer\s+)[A-Za-z0-9._\-+/=]{8,}", re.IGNORECASE),
    re.compile(r"\b(sk-[A-Za-z0-9_\-]{12,})"),
    re.compile(r"\b(gh[pousr]_[A-Za-z0-9]{16,})"),
    re.compile(r"\b(github_pat_[A-Za-z0-9_]{20,})"),
    re.compile(r"\b(xox[baprs]-[A-Za-z0-9\-]{12,})"),
    re.compile(r"\b(AKIA[0-9A-Z]{16})\b"),
    re.compile(
        r"-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z ]*PRIVATE KEY-----"
    ),
    re.compile(
        r"(\b[A-Z0-9_]*(?:API_KEY|SECRET|TOKEN|PASSWORD|PASSWD)\b\s*[:=]\s*['\"]?)([^\s'\"]{6,})",
        re.IGNORECASE,
    ),
)

BASE64_BLOB_PATTERN = re.compile(r"[A-Za-z0-9+/=]{240,}")
USER_REQUEST_WRAPPER = re.compile(r"</?USER_REQUEST>", re.IGNORECASE)
CLAUDE_SKILL_HEADER = re.compile(r"Base directory for this skill:\s*([^\s\n]+)")


@dataclasses.dataclass
class NormalizedEvent:
    index: int
    line: int
    kind: str  # user, assistant, tool_call, tool_result, compaction, system
    timestamp: str | None = None
    text: str = ""
    tool_name: str | None = None
    tool_target: str | None = None
    is_error: bool = False
    skill_name: str | None = None
    is_subagent: bool = False


def redact_secrets(text: str) -> str:
    """Redact common credential patterns and huge base64 blobs."""
    if not text:
        return text
    cleaned = text
    cleaned = SECRET_PATTERNS[0].sub(r"\1[REDACTED]", cleaned)
    for pattern in SECRET_PATTERNS[1:7]:
        cleaned = pattern.sub("[REDACTED]", cleaned)
    cleaned = SECRET_PATTERNS[7].sub(r"\1[REDACTED]", cleaned)
    cleaned = BASE64_BLOB_PATTERN.sub("[BINARY_OR_BASE64_OMITTED]", cleaned)
    return cleaned


def truncate_text(text: str, max_chars: int) -> str:
    cleaned = redact_secrets(text).strip()
    if len(cleaned) <= max_chars:
        return cleaned
    omitted = len(cleaned) - max_chars
    return f"{cleaned[:max_chars]} ... [truncated {omitted} chars]"


def single_line_preview(text: str, max_chars: int = 160) -> str:
    collapsed = " ".join(USER_REQUEST_WRAPPER.sub("", text).split())
    return truncate_text(collapsed, max_chars)


def is_binary_file(path: Path) -> bool:
    try:
        with path.open("rb") as handle:
            chunk = handle.read(2048)
    except OSError:
        return False
    return b"\x00" in chunk


def extract_tool_target(args: Any) -> str:
    if isinstance(args, str):
        try:
            args = json.loads(args)
        except json.JSONDecodeError:
            return single_line_preview(args, 80)
    if not isinstance(args, dict):
        return ""
    for key in ("command", "cmd", "CommandLine", "file_path", "path", "Path", "pattern", "query", "skill", "url"):
        val = args.get(key)
        if isinstance(val, str) and val.strip():
            return single_line_preview(val, 80)
    return ""


def looks_like_compaction(text: str) -> bool:
    lower = text.lower()
    return any(marker in lower for marker in COMPACTION_MARKERS)


def looks_like_error_output(text: str) -> bool:
    lower = text.lower()
    return (
        "exited with code " in lower and "exited with code 0" not in lower
    ) or lower.startswith("error:") or "traceback (most recent call last)" in lower


def detect_harness(first_records: list[dict[str, Any]], path: Path) -> str:
    path_str = str(path)
    if ".gemini/antigravity-cli/" in path_str:
        return "antigravity"
    if ".codex/sessions/" in path_str:
        return "codex"
    if ".claude/projects/" in path_str:
        return "claude-code"
    if "agent-transcripts" in path_str:
        return "cursor"

    for rec in first_records:
        if "step_index" in rec and "source" in rec and "type" in rec:
            return "antigravity"
        if rec.get("type") in ("session_meta", "response_item", "event_msg", "turn_context"):
            return "codex"
        if rec.get("type") in ("user", "assistant", "system", "custom-title") and (
            "message" in rec or "sessionId" in rec
        ):
            return "claude-code"
    return "generic-jsonl"


def normalize_claude_record(rec: dict[str, Any], line_no: int) -> list[NormalizedEvent]:
    events: list[NormalizedEvent] = []
    rec_type = rec.get("type")
    ts = rec.get("timestamp") if isinstance(rec.get("timestamp"), str) else None
    msg = rec.get("message") if isinstance(rec.get("message"), dict) else {}
    content = msg.get("content")

    if rec_type == "user":
        if isinstance(content, str):
            text = content.strip()
            if not text:
                return events
            if looks_like_compaction(text):
                events.append(NormalizedEvent(0, line_no, "compaction", ts, text))
            elif CLAUDE_SKILL_HEADER.search(text):
                skill_path = CLAUDE_SKILL_HEADER.search(text).group(1)  # type: ignore[union-attr]
                events.append(
                    NormalizedEvent(0, line_no, "system", ts, f"Loaded skill: {Path(skill_path).name}", skill_name=Path(skill_path).name)
                )
            elif text.startswith(("<local-command-", "<command-name>", "<system-reminder>")):
                events.append(NormalizedEvent(0, line_no, "system", ts, text))
            elif text.startswith("Another Claude session sent a message:") or text.startswith("<agent-message"):
                events.append(NormalizedEvent(0, line_no, "system", ts, text))
            else:
                events.append(NormalizedEvent(0, line_no, "user", ts, text))
        elif isinstance(content, list):
            for item in content:
                if not isinstance(item, dict):
                    continue
                itype = item.get("type")
                if itype == "tool_result":
                    raw = item.get("content", "")
                    if isinstance(raw, list):
                        raw = " ".join(
                            c.get("text", "") for c in raw if isinstance(c, dict) and isinstance(c.get("text"), str)
                        )
                    text = str(raw)
                    is_err = bool(item.get("is_error"))
                    events.append(NormalizedEvent(0, line_no, "tool_result", ts, text, is_error=is_err))
                elif itype == "text":
                    text = str(item.get("text", "")).strip()
                    if not text:
                        continue
                    if looks_like_compaction(text):
                        events.append(NormalizedEvent(0, line_no, "compaction", ts, text))
                    elif CLAUDE_SKILL_HEADER.search(text):
                        skill_path = CLAUDE_SKILL_HEADER.search(text).group(1)  # type: ignore[union-attr]
                        events.append(
                            NormalizedEvent(
                                0, line_no, "system", ts, f"Loaded skill: {Path(skill_path).name}", skill_name=Path(skill_path).name
                            )
                        )
                    elif text.startswith("<"):
                        events.append(NormalizedEvent(0, line_no, "system", ts, text))
                    else:
                        events.append(NormalizedEvent(0, line_no, "user", ts, text))

    elif rec_type == "assistant" and isinstance(content, list):
        text_parts: list[str] = []
        for item in content:
            if not isinstance(item, dict):
                continue
            itype = item.get("type")
            if itype == "text" and isinstance(item.get("text"), str):
                text_parts.append(item["text"])
            elif itype == "tool_use":
                name = str(item.get("name", "unknown"))
                inp = item.get("input")
                target = extract_tool_target(inp)
                skill_name = inp.get("skill") if name == "Skill" and isinstance(inp, dict) else None
                events.append(
                    NormalizedEvent(
                        0,
                        line_no,
                        "tool_call",
                        ts,
                        f"{name}({target})" if target else name,
                        tool_name=name,
                        tool_target=target,
                        skill_name=str(skill_name) if skill_name else None,
                        is_subagent=name.lower() in SUBAGENT_TOOL_NAMES,
                    )
                )
        if text_parts:
            events.insert(0, NormalizedEvent(0, line_no, "assistant", ts, "\n".join(text_parts)))
    elif rec_type == "system":
        text = str(rec.get("content", "") or msg.get("content", "")).strip()
        if text and looks_like_compaction(text):
            events.append(NormalizedEvent(0, line_no, "compaction", ts, text))

    return events


def normalize_antigravity_record(rec: dict[str, Any], line_no: int) -> list[NormalizedEvent]:
    events: list[NormalizedEvent] = []
    rec_type = rec.get("type")
    ts = rec.get("created_at") if isinstance(rec.get("created_at"), str) else None
    content = str(rec.get("content", "") or "")

    if rec_type == "USER_INPUT":
        if rec.get("source") == "USER_EXPLICIT" and content.strip():
            events.append(NormalizedEvent(0, line_no, "user", ts, content))
        elif content.strip():
            events.append(NormalizedEvent(0, line_no, "system", ts, content))
    elif rec_type == "PLANNER_RESPONSE":
        if content.strip():
            events.append(NormalizedEvent(0, line_no, "assistant", ts, content))
        tool_calls = rec.get("tool_calls")
        if isinstance(tool_calls, list):
            for tc in tool_calls:
                if not isinstance(tc, dict):
                    continue
                name = str(tc.get("name", "unknown"))
                target = extract_tool_target(tc.get("arguments") or tc.get("args"))
                skill_name = None
                if name == "read_file" and target.endswith("SKILL.md"):
                    skill_name = Path(target).parent.name
                events.append(
                    NormalizedEvent(
                        0,
                        line_no,
                        "tool_call",
                        ts,
                        f"{name}({target})" if target else name,
                        tool_name=name,
                        tool_target=target,
                        skill_name=skill_name,
                        is_subagent=name.lower() in SUBAGENT_TOOL_NAMES,
                    )
                )
    elif rec_type == "GENERIC":
        status = str(rec.get("status", "")).upper()
        is_err = status == "ERROR" or looks_like_error_output(content)
        events.append(NormalizedEvent(0, line_no, "tool_result", ts, content, is_error=is_err))
    elif content and looks_like_compaction(content):
        events.append(NormalizedEvent(0, line_no, "compaction", ts, content))

    return events


def normalize_codex_record(rec: dict[str, Any], line_no: int) -> list[NormalizedEvent]:
    events: list[NormalizedEvent] = []
    rec_type = rec.get("type")
    ts = rec.get("timestamp") if isinstance(rec.get("timestamp"), str) else None
    payload = rec.get("payload") if isinstance(rec.get("payload"), dict) else {}

    if rec_type == "response_item":
        ptype = payload.get("type")
        if ptype == "message":
            role = payload.get("role")
            parts = payload.get("content")
            texts: list[str] = []
            if isinstance(parts, list):
                for part in parts:
                    if isinstance(part, dict) and isinstance(part.get("text"), str):
                        texts.append(part["text"])
            elif isinstance(parts, str):
                texts.append(parts)
            joined = "\n".join(texts).strip()
            if not joined:
                return events
            if looks_like_compaction(joined):
                events.append(NormalizedEvent(0, line_no, "compaction", ts, joined))
            elif role == "user":
                events.append(NormalizedEvent(0, line_no, "user", ts, joined))
            elif role == "assistant":
                events.append(NormalizedEvent(0, line_no, "assistant", ts, joined))
        elif ptype in ("function_call", "custom_tool_call"):
            name = str(payload.get("name", "unknown"))
            target = extract_tool_target(payload.get("arguments") or payload.get("input"))
            events.append(
                NormalizedEvent(
                    0,
                    line_no,
                    "tool_call",
                    ts,
                    f"{name}({target})" if target else name,
                    tool_name=name,
                    tool_target=target,
                    is_subagent=name.lower() in SUBAGENT_TOOL_NAMES,
                )
            )
        elif ptype in ("function_call_output", "custom_tool_call_output"):
            out = str(payload.get("output", ""))
            events.append(
                NormalizedEvent(0, line_no, "tool_result", ts, out, is_error=looks_like_error_output(out))
            )
    elif rec_type == "event_msg" and payload.get("type") == "context_compacted":
        events.append(NormalizedEvent(0, line_no, "compaction", ts, "Codex context compacted"))

    return events


def normalize_generic_record(rec: dict[str, Any], line_no: int) -> list[NormalizedEvent]:
    events: list[NormalizedEvent] = []
    ts = rec.get("timestamp") or rec.get("created_at")
    ts_str = ts if isinstance(ts, str) else None
    role = str(rec.get("role", rec.get("type", ""))).lower()
    content = rec.get("content", "")
    if isinstance(content, list):
        content = " ".join(
            str(item.get("text", "")) if isinstance(item, dict) else str(item) for item in content
        )
    text = str(content or "").strip()
    if not text:
        return events
    if looks_like_compaction(text):
        events.append(NormalizedEvent(0, line_no, "compaction", ts_str, text))
    elif role == "user":
        events.append(NormalizedEvent(0, line_no, "user", ts_str, text))
    elif role == "assistant":
        events.append(NormalizedEvent(0, line_no, "assistant", ts_str, text))
    elif role in ("tool", "tool_result"):
        events.append(
            NormalizedEvent(
                0, line_no, "tool_result", ts_str, text, is_error=bool(rec.get("is_error")) or looks_like_error_output(text)
            )
        )
    return events


def load_transcript(path: Path) -> tuple[str, str | None, list[NormalizedEvent], int]:
    """Stream and normalize a transcript file. Returns (harness, cwd, events, malformed_lines)."""
    if is_binary_file(path):
        raise ValueError(f"unsupported_format: binary file cannot be parsed as JSONL ({path})")

    raw_first: list[dict[str, Any]] = []
    malformed = 0
    total_lines = 0

    with path.open("r", encoding="utf-8", errors="replace") as handle:
        for line in handle:
            stripped = line.strip()
            if not stripped:
                continue
            total_lines += 1
            try:
                obj = json.loads(stripped)
            except json.JSONDecodeError:
                malformed += 1
                continue
            if isinstance(obj, dict):
                raw_first.append(obj)
                if len(raw_first) >= 15:
                    break

    if total_lines > 0 and not raw_first:
        raise ValueError(f"unsupported_format: file is not valid JSONL ({path})")

    harness = detect_harness(raw_first, path)
    cwd: str | None = None
    events: list[NormalizedEvent] = []
    malformed = 0

    normalizer = {
        "claude-code": normalize_claude_record,
        "antigravity": normalize_antigravity_record,
        "codex": normalize_codex_record,
    }.get(harness, normalize_generic_record)

    with path.open("r", encoding="utf-8", errors="replace") as handle:
        for line_no, line in enumerate(handle, start=1):
            stripped = line.strip()
            if not stripped:
                continue
            try:
                obj = json.loads(stripped)
            except json.JSONDecodeError:
                malformed += 1
                continue
            if not isinstance(obj, dict):
                malformed += 1
                continue
            if harness == "codex" and obj.get("type") == "session_meta":
                payload = obj.get("payload")
                if isinstance(payload, dict) and isinstance(payload.get("cwd"), str):
                    cwd = payload["cwd"]
            elif harness == "claude-code" and cwd is None and isinstance(obj.get("cwd"), str):
                cwd = obj["cwd"]
            for ev in normalizer(obj, line_no):
                ev.index = len(events) + 1
                events.append(ev)

    return harness, cwd, events, malformed


def detect_repeated_loops(events: list[NormalizedEvent], min_repeats: int = 3) -> list[dict[str, Any]]:
    """Flag repeated identical tool+target calls occurring within a sliding window."""
    tool_events = [e for e in events if e.kind == "tool_call" and e.tool_name]
    loops: list[dict[str, Any]] = []
    seen_keys: set[tuple[str, str, int]] = set()

    window = 8
    for i, ev in enumerate(tool_events):
        sig = (ev.tool_name or "", ev.tool_target or "")
        if not sig[1]:
            continue
        matches = [
            cand for cand in tool_events[i : i + window] if (cand.tool_name or "", cand.tool_target or "") == sig
        ]
        if len(matches) >= min_repeats:
            bucket = (sig[0], sig[1], matches[0].index // 10)
            if bucket not in seen_keys:
                seen_keys.add(bucket)
                loops.append(
                    {
                        "tool": sig[0],
                        "target": sig[1],
                        "count_in_window": len(matches),
                        "start_event": matches[0].index,
                        "end_event": matches[-1].index,
                    }
                )
    return loops


def has_separate_subagent_transcripts(path: Path, harness: str) -> bool:
    if harness == "claude-code":
        sibling_dir = path.with_suffix("")
        if sibling_dir.is_dir():
            sub_dir = sibling_dir / "subagents"
            if sub_dir.is_dir() and any(sub_dir.iterdir()):
                return True
            if any(sibling_dir.glob("*.jsonl")):
                return True
    return False


def build_telemetry(path: Path) -> dict[str, Any]:
    harness, cwd, events, malformed = load_transcript(path)
    tool_counts: collections.Counter[str] = collections.Counter()
    tool_errors: list[dict[str, Any]] = []
    compactions: list[dict[str, Any]] = []
    user_turns: list[dict[str, Any]] = []
    skills_loaded: list[str] = []
    seen_skills: set[str] = set()
    subagents_spawned = 0

    timestamps = [e.timestamp for e in events if e.timestamp]
    for ev in events:
        if ev.skill_name and ev.skill_name not in seen_skills:
            seen_skills.add(ev.skill_name)
            skills_loaded.append(ev.skill_name)
        if ev.kind == "tool_call" and ev.tool_name:
            tool_counts[ev.tool_name] += 1
            if ev.is_subagent:
                subagents_spawned += 1
        elif ev.kind == "tool_result" and ev.is_error:
            tool_errors.append(
                {
                    "event": ev.index,
                    "line": ev.line,
                    "preview": single_line_preview(ev.text, 120),
                }
            )
        elif ev.kind == "compaction":
            if not compactions or ev.index - compactions[-1]["event"] > 2:
                compactions.append({"event": ev.index, "line": ev.line, "timestamp": ev.timestamp})
        elif ev.kind == "user":
            user_turns.append(
                {
                    "event": ev.index,
                    "line": ev.line,
                    "timestamp": ev.timestamp,
                    "preview": single_line_preview(ev.text, 140),
                }
            )

    loops = detect_repeated_loops(events)
    separate_subagents = has_separate_subagent_transcripts(path, harness) or subagents_spawned > 0

    return {
        "path": str(path),
        "harness": harness,
        "cwd": cwd,
        "total_events": len(events),
        "malformed_lines": malformed,
        "first_timestamp": timestamps[0] if timestamps else None,
        "last_timestamp": timestamps[-1] if timestamps else None,
        "user_turns_total": len(user_turns),
        "tool_calls_total": sum(tool_counts.values()),
        "tool_counts": dict(tool_counts.most_common(15)),
        "tool_errors_total": len(tool_errors),
        "tool_errors_sample": tool_errors[:15],
        "compactions": compactions,
        "repeated_loops": loops,
        "skills_loaded": skills_loaded,
        "subagents_spawned": subagents_spawned,
        "separate_subagent_transcripts": separate_subagents,
        "user_turns": user_turns,
    }


def format_telemetry_markdown(data: dict[str, Any]) -> str:
    lines = [
        f"# Trajectory Telemetry ({data['harness']})",
        f"- **Path**: `{data['path']}`",
        f"- **Events**: {data['total_events']} (malformed lines skipped: {data['malformed_lines']})",
        f"- **Window**: {data['first_timestamp'] or 'unknown'} -> {data['last_timestamp'] or 'unknown'}",
        f"- **User turns**: {data['user_turns_total']}",
        f"- **Tool calls**: {data['tool_calls_total']} (errors: {data['tool_errors_total']})",
        f"- **Compactions**: {len(data['compactions'])}"
        + (
            " at events " + ", ".join(f"#{c['event']}" for c in data["compactions"])
            if data["compactions"]
            else ""
        ),
        f"- **Subagents spawned**: {data['subagents_spawned']}"
        + (
            " (separate subagent transcripts were not traversed)"
            if data["separate_subagent_transcripts"]
            else ""
        ),
        f"- **Skills loaded**: {', '.join(data['skills_loaded']) if data['skills_loaded'] else 'none detected'}",
    ]
    if data["tool_counts"]:
        top_tools = ", ".join(f"{k}: {v}" for k, v in data["tool_counts"].items())
        lines.append(f"- **Top tools**: {top_tools}")

    if data["repeated_loops"]:
        lines.append("\n## Repeated Tool-Call Loops")
        for lp in data["repeated_loops"]:
            lines.append(
                f"- Events #{lp['start_event']}..#{lp['end_event']}: `{lp['tool']}` on `{lp['target']}` ({lp['count_in_window']}x in window)"
            )

    if data["tool_errors_sample"]:
        lines.append("\n## Tool Errors (Sample)")
        for err in data["tool_errors_sample"]:
            lines.append(f"- Event #{err['event']} (L{err['line']}): {err['preview']}")

    if data["user_turns"]:
        lines.append("\n## User Turn Spine")
        for turn in data["user_turns"]:
            ts = f" [{turn['timestamp']}]" if turn["timestamp"] else ""
            lines.append(f"- #{turn['event']} (L{turn['line']}){ts}: {turn['preview']}")

    return "\n".join(lines)


def format_slice(path: Path, slice_spec: str, max_chars: int) -> str:
    try:
        start_s, end_s = slice_spec.split(":", 1)
        start, end = int(start_s), int(end_s)
    except ValueError as exc:
        raise ValueError(f"invalid --slice format '{slice_spec}'; expected START:END (e.g. 10:30)") from exc
    if start < 1 or end < start:
        raise ValueError(f"invalid --slice range '{slice_spec}'; expected 1 <= START <= END")

    harness, _, events, _ = load_transcript(path)
    selected = [e for e in events if start <= e.index <= end]
    out = [f"# Slice #{start}..#{end} ({harness}, total events: {len(events)})"]
    for ev in selected:
        flags = []
        if ev.is_error:
            flags.append("ERROR")
        if ev.is_subagent:
            flags.append("SUBAGENT")
        if ev.skill_name:
            flags.append(f"SKILL:{ev.skill_name}")
        flag_str = f" [{' '.join(flags)}]" if flags else ""
        ts = f" {ev.timestamp}" if ev.timestamp else ""
        body = truncate_text(ev.text, max_chars)
        out.append(f"\n### #{ev.index} (L{ev.line}) {ev.kind.upper()}{flag_str}{ts}\n{body}")
    return "\n".join(out)


def slugify_cwd(cwd: str) -> str:
    return re.sub(r"[^A-Za-z0-9]", "-", os.path.abspath(cwd))


def peek_session_metadata(path: Path, harness: str) -> dict[str, Any]:
    """Read only the opening metadata and first user message—never the full body."""
    first_prompt = ""
    cwd: str | None = None
    if harness == "claude-code":
        cwd = path.parent.name
    try:
        with path.open("r", encoding="utf-8", errors="replace") as handle:
            for idx, line in enumerate(handle):
                if idx >= 40:
                    break
                stripped = line.strip()
                if not stripped:
                    continue
                try:
                    obj = json.loads(stripped)
                except json.JSONDecodeError:
                    continue
                if not isinstance(obj, dict):
                    continue
                if harness == "codex" and obj.get("type") == "session_meta":
                    pl = obj.get("payload")
                    if isinstance(pl, dict) and isinstance(pl.get("cwd"), str):
                        cwd = pl["cwd"]
                normalizer = {
                    "claude-code": normalize_claude_record,
                    "antigravity": normalize_antigravity_record,
                    "codex": normalize_codex_record,
                }.get(harness, normalize_generic_record)
                for ev in normalizer(obj, idx + 1):
                    if ev.kind == "user" and ev.text.strip():
                        first_prompt = single_line_preview(ev.text, 120)
                        break
                if first_prompt:
                    break
    except OSError:
        pass

    mtime = path.stat().st_mtime
    iso_mtime = datetime.datetime.fromtimestamp(mtime, tz=datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    session_id = path.parent.parent.parent.name if harness == "antigravity" else path.stem
    return {
        "session_id": session_id,
        "harness": harness,
        "cwd": cwd,
        "mtime": iso_mtime,
        "mtime_epoch": mtime,
        "path": str(path),
        "opening_prompt": first_prompt,
    }


def discover_transcript_files(search_root: Path) -> list[tuple[Path, str]]:
    found: list[tuple[Path, str]] = []
    claude_dir = search_root / ".claude" / "projects"
    if claude_dir.is_dir():
        for p in claude_dir.glob("*/*.jsonl"):
            found.append((p, "claude-code"))

    codex_dir = search_root / ".codex" / "sessions"
    if codex_dir.is_dir():
        for p in codex_dir.rglob("*.jsonl"):
            found.append((p, "codex"))

    agy_dir = search_root / ".gemini" / "antigravity-cli" / "brain"
    if agy_dir.is_dir():
        for p in agy_dir.glob("*/.system_generated/logs/transcript.jsonl"):
            found.append((p, "antigravity"))

    cursor_dir = search_root / ".cursor" / "projects"
    if cursor_dir.is_dir():
        for p in cursor_dir.glob("*/agent-transcripts/*.jsonl"):
            found.append((p, "cursor"))

    return found


def list_recent_sessions(search_root: Path, cwd: str | None, limit: int) -> list[dict[str, Any]]:
    candidates = discover_transcript_files(search_root)
    candidates.sort(key=lambda item: item[0].stat().st_mtime, reverse=True)

    target_slug = slugify_cwd(cwd) if cwd else None
    target_abs = os.path.abspath(cwd) if cwd else None

    results: list[dict[str, Any]] = []
    for path, harness in candidates:
        if len(results) >= limit:
            break
        if target_slug and harness == "claude-code" and path.parent.name != target_slug:
            continue
        meta = peek_session_metadata(path, harness)
        if target_abs and harness == "codex" and meta["cwd"] and os.path.abspath(meta["cwd"]) != target_abs:
            continue
        results.append(meta)
    return results


def resolve_target(target: str, search_root: Path) -> Path:
    direct = Path(target).expanduser()
    if direct.is_file():
        return direct

    matches = [
        p
        for p, harness in discover_transcript_files(search_root)
        if target in (p.stem, p.parent.parent.parent.name if harness == "antigravity" else "")
        or target in p.name
    ]
    if not matches:
        raise FileNotFoundError(f"Transcript not found for '{target}' under {search_root}")
    if len(matches) > 1:
        listed = "\n".join(f"  - {m}" for m in matches)
        raise RuntimeError(f"Ambiguous session ID '{target}'; pass an explicit path:\n{listed}")
    return matches[0]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Extract trajectory telemetry and bounded slices from agent transcripts.")
    parser.add_argument("target", nargs="?", help="Path to a transcript file or a session ID.")
    parser.add_argument("--list-recent", action="store_true", help="List recent sessions (metadata + opening prompt only).")
    parser.add_argument("--cwd", help="Optional working directory filter for --list-recent.")
    parser.add_argument("--limit", type=int, default=15, help="Max sessions returned by --list-recent (default: 15).")
    parser.add_argument("--slice", dest="slice_spec", help="Return bounded normalized events for START:END (1-indexed).")
    parser.add_argument("--max-chars", type=int, default=1200, help="Max characters per event in --slice (default: 1200).")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown", help="Output format.")
    parser.add_argument(
        "--search-root",
        default=str(Path.home()),
        help="Root directory containing .claude/.codex/.gemini/.cursor (default: $HOME).",
    )
    args = parser.parse_args(argv)
    search_root = Path(args.search_root).expanduser()

    try:
        if args.list_recent:
            sessions = list_recent_sessions(search_root, args.cwd, args.limit)
            if args.format == "json":
                print(json.dumps({"sessions": sessions}, indent=2))
            else:
                if not sessions:
                    print("No recent transcripts found.")
                for s in sessions:
                    print(f"- `{s['session_id']}` ({s['harness']}, {s['mtime']}): {s['opening_prompt'] or '(no user prompt)'}")
                    print(f"  path: `{s['path']}`")
            return 0

        if not args.target:
            parser.error("provide a transcript path/session ID or --list-recent")

        path = resolve_target(args.target, search_root)
        if args.slice_spec:
            print(format_slice(path, args.slice_spec, args.max_chars))
            return 0

        telemetry = build_telemetry(path)
        if args.format == "json":
            print(json.dumps(telemetry, indent=2))
        else:
            print(format_telemetry_markdown(telemetry))
        return 0
    except (FileNotFoundError, RuntimeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
