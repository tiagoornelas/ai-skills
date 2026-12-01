#!/usr/bin/env python3
"""Behavior tests for skills/trajectory-review/scripts/extract_trajectory.py."""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT_PATH = REPO_ROOT / "skills" / "trajectory-review" / "scripts" / "extract_trajectory.py"


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT_PATH), *args],
        capture_output=True,
        text=True,
        check=False,
    )


def write_jsonl(path: Path, records: list[object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for record in records:
            if isinstance(record, str):
                handle.write(record + "\n")
            else:
                handle.write(json.dumps(record) + "\n")


class ExtractTrajectoryTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_claude_code_telemetry_extracts_signals_and_tolerates_malformed_line(self) -> None:
        session_dir = self.root / ".claude" / "projects" / "-Users-dev-demo"
        transcript = session_dir / "11111111-1111-1111-1111-111111111111.jsonl"
        subagent_dir = session_dir / "11111111-1111-1111-1111-111111111111" / "subagents"
        subagent_dir.mkdir(parents=True)
        (subagent_dir / "agent-1.jsonl").write_text("{}\n", encoding="utf-8")

        records = [
            {
                "type": "user",
                "timestamp": "2026-12-01T10:00:00Z",
                "message": {"role": "user", "content": "Fix the checkout bug"},
            },
            {
                "type": "assistant",
                "timestamp": "2026-12-01T10:00:05Z",
                "message": {
                    "role": "assistant",
                    "content": [
                        {"type": "tool_use", "id": "t1", "name": "Skill", "input": {"skill": "coding"}},
                        {"type": "tool_use", "id": "t2", "name": "Bash", "input": {"command": "pytest tests/checkout.py"}},
                    ],
                },
            },
            {
                "type": "user",
                "timestamp": "2026-12-01T10:00:06Z",
                "message": {
                    "role": "user",
                    "content": [{"type": "tool_result", "tool_use_id": "t2", "is_error": True, "content": "AssertionError"}],
                },
            },
            {
                "type": "assistant",
                "timestamp": "2026-12-01T10:00:10Z",
                "message": {
                    "role": "assistant",
                    "content": [
                        {"type": "tool_use", "id": "t3", "name": "Bash", "input": {"command": "pytest tests/checkout.py"}},
                    ],
                },
            },
            {
                "type": "assistant",
                "timestamp": "2026-12-01T10:00:15Z",
                "message": {
                    "role": "assistant",
                    "content": [
                        {"type": "tool_use", "id": "t4", "name": "Bash", "input": {"command": "pytest tests/checkout.py"}},
                        {"type": "tool_use", "id": "t5", "name": "Agent", "input": {"description": "Check callers"}},
                    ],
                },
            },
            {
                "type": "system",
                "timestamp": "2026-12-01T10:04:59Z",
                "content": "Conversation compacted",
            },
            {
                "type": "user",
                "timestamp": "2026-12-01T10:05:00Z",
                "message": {
                    "role": "user",
                    "content": "This session is being continued from a previous conversation that ran out of context.",
                },
            },
            {
                "type": "user",
                "timestamp": "2026-12-01T10:05:01Z",
                "message": {
                    "role": "user",
                    "content": "<system-reminder>tools-used-before-summary</system-reminder>",
                },
            },
            {
                "type": "user",
                "timestamp": "2026-12-01T10:06:00Z",
                "message": {"role": "user", "content": "The page is still blank"},
            },
            "{not valid json trailing flush",
        ]
        write_jsonl(transcript, records)

        result = run_cli(str(transcript), "--format", "json")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        data = json.loads(result.stdout)

        self.assertEqual(data["harness"], "claude-code")
        self.assertEqual(data["malformed_lines"], 1)
        self.assertEqual(data["tool_calls_total"], 5)
        self.assertEqual(data["tool_errors_total"], 1)
        self.assertEqual(data["subagents_spawned"], 1)
        self.assertTrue(data["separate_subagent_transcripts"])
        self.assertIn("coding", data["skills_loaded"])
        self.assertEqual(len(data["compactions"]), 1)
        self.assertGreaterEqual(len(data["repeated_loops"]), 1)
        self.assertEqual(data["first_timestamp"], "2026-12-01T10:00:00Z")
        self.assertEqual(data["last_timestamp"], "2026-12-01T10:06:00Z")
        self.assertEqual(len(data["user_turns"]), 2)
        self.assertIn("blank", data["user_turns"][1]["preview"])

    def test_antigravity_telemetry_extracts_turns_and_tool_calls(self) -> None:
        transcript = (
            self.root
            / ".gemini"
            / "antigravity-cli"
            / "brain"
            / "22222222-2222-2222-2222-222222222222"
            / ".system_generated"
            / "logs"
            / "transcript.jsonl"
        )
        records = [
            {
                "step_index": 0,
                "source": "USER_EXPLICIT",
                "type": "USER_INPUT",
                "status": "DONE",
                "created_at": "2026-12-01T11:00:00Z",
                "content": "<USER_REQUEST>\nRefactor the parser\n</USER_REQUEST>",
            },
            {
                "step_index": 1,
                "source": "MODEL",
                "type": "PLANNER_RESPONSE",
                "status": "DONE",
                "created_at": "2026-12-01T11:00:05Z",
                "tool_calls": [
                    {"name": "read_file", "arguments": {"Path": "/tmp/a.py"}},
                    {"name": "invoke_subagent", "arguments": {"Role": "Reviewer"}},
                ],
            },
            {
                "step_index": 2,
                "source": "MODEL",
                "type": "GENERIC",
                "status": "ERROR",
                "created_at": "2026-12-01T11:00:08Z",
                "content": "Command exited with code 1",
            },
        ]
        write_jsonl(transcript, records)

        result = run_cli(str(transcript), "--format", "json")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        data = json.loads(result.stdout)

        self.assertEqual(data["harness"], "antigravity")
        self.assertEqual(data["tool_calls_total"], 2)
        self.assertEqual(data["tool_errors_total"], 1)
        self.assertEqual(data["subagents_spawned"], 1)
        self.assertEqual(len(data["user_turns"]), 1)
        self.assertIn("Refactor the parser", data["user_turns"][0]["preview"])

    def test_codex_telemetry_extracts_cwd_messages_and_tools(self) -> None:
        transcript = self.root / ".codex" / "sessions" / "2026" / "12" / "01" / "rollout-33333333.jsonl"
        records = [
            {
                "timestamp": "2026-12-01T12:00:00Z",
                "type": "session_meta",
                "payload": {"id": "33333333", "cwd": "/Users/dev/demo"},
            },
            {
                "timestamp": "2026-12-01T12:00:01Z",
                "type": "response_item",
                "payload": {
                    "type": "message",
                    "role": "user",
                    "content": [{"type": "input_text", "text": "Audit the billing job"}],
                },
            },
            {
                "timestamp": "2026-12-01T12:00:03Z",
                "type": "response_item",
                "payload": {
                    "type": "function_call",
                    "name": "exec_command",
                    "arguments": "{\"cmd\": \"pytest\"}",
                },
            },
            {
                "timestamp": "2026-12-01T12:00:04Z",
                "type": "response_item",
                "payload": {
                    "type": "function_call_output",
                    "output": "Process exited with code 1\nFAIL",
                },
            },
        ]
        write_jsonl(transcript, records)

        result = run_cli(str(transcript), "--format", "json")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        data = json.loads(result.stdout)

        self.assertEqual(data["harness"], "codex")
        self.assertEqual(data["cwd"], "/Users/dev/demo")
        self.assertEqual(data["tool_calls_total"], 1)
        self.assertEqual(data["tool_errors_total"], 1)
        self.assertEqual(len(data["user_turns"]), 1)
        self.assertIn("Audit the billing job", data["user_turns"][0]["preview"])

    def test_slice_caps_payload_and_redacts_secrets(self) -> None:
        transcript = self.root / "generic.jsonl"
        huge_body = "detail " * 100
        records = [
            {"role": "user", "content": "Check auth header Bearer secret-token-12345"},
            {
                "role": "assistant",
                "content": f"Using sk-live1234567890abcdef and API_KEY=my_super_secret_val {huge_body}",
            },
        ]
        write_jsonl(transcript, records)

        result = run_cli(str(transcript), "--slice", "1:2", "--max-chars", "180")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        out = result.stdout
        self.assertNotIn("secret-token-12345", out)
        self.assertNotIn("sk-live1234567890abcdef", out)
        self.assertNotIn("my_super_secret_val", out)
        self.assertIn("[REDACTED]", out)
        self.assertIn("truncated", out)

    def test_list_recent_filters_by_cwd_and_includes_cwdless_harnesses(self) -> None:
        claude_match = self.root / ".claude" / "projects" / "-Users-dev-alpha" / "aaaa.jsonl"
        claude_other = self.root / ".claude" / "projects" / "-Users-dev-beta" / "bbbb.jsonl"
        agy_session = (
            self.root
            / ".gemini"
            / "antigravity-cli"
            / "brain"
            / "cccc"
            / ".system_generated"
            / "logs"
            / "transcript.jsonl"
        )
        write_jsonl(claude_match, [{"type": "user", "message": {"content": "Alpha task"}}])
        write_jsonl(claude_other, [{"type": "user", "message": {"content": "Beta task"}}])
        write_jsonl(
            agy_session,
            [{"step_index": 0, "type": "USER_INPUT", "source": "USER_EXPLICIT", "content": "Antigravity task"}],
        )

        result = run_cli(
            "--list-recent",
            "--search-root",
            str(self.root),
            "--cwd",
            "/Users/dev/alpha",
            "--format",
            "json",
        )
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        sessions = json.loads(result.stdout)["sessions"]
        ids = {s["session_id"] for s in sessions}
        self.assertIn("aaaa", ids)
        self.assertIn("cccc", ids)
        self.assertNotIn("bbbb", ids)

    def test_session_id_resolution_and_unsupported_format_errors(self) -> None:
        binary_file = self.root / "conversation.db"
        binary_file.write_bytes(b"SQLite format 3\x00\x01\x02")
        bad = run_cli(str(binary_file), "--format", "json")
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn("unsupported_format", bad.stderr)

        missing = run_cli("nonexistent-id-9999", "--search-root", str(self.root))
        self.assertNotEqual(missing.returncode, 0)
        self.assertIn("not found", missing.stderr.lower())

        dup_a = self.root / ".claude" / "projects" / "-a" / "shared-id.jsonl"
        dup_b = self.root / ".claude" / "projects" / "-b" / "shared-id.jsonl"
        write_jsonl(dup_a, [{"type": "user", "message": {"content": "One"}}])
        write_jsonl(dup_b, [{"type": "user", "message": {"content": "Two"}}])
        amb = run_cli("shared-id", "--search-root", str(self.root))
        self.assertNotEqual(amb.returncode, 0)
        self.assertIn("ambiguous", amb.stderr.lower())


if __name__ == "__main__":
    unittest.main()
