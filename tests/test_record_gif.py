#!/usr/bin/env python3

import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = REPO_ROOT / "skills" / "record-gif" / "scripts"
MAKE_GIF = SCRIPTS / "make-gif.sh"
CONTACT_SHEET = SCRIPTS / "contact-sheet.sh"


def run(*args: object) -> subprocess.CompletedProcess[str]:
    return subprocess.run([str(a) for a in args], capture_output=True, text=True, check=False)


def probe(path: Path) -> dict:
    result = run(
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height:format=duration", "-of", "json", path,
    )
    data = json.loads(result.stdout)
    stream = data["streams"][0]
    return {"width": stream["width"], "height": stream["height"], "duration": float(data["format"].get("duration", 0))}


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg is not installed")
class RecordGifScriptsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls._tmp = tempfile.TemporaryDirectory()
        cls.root = Path(cls._tmp.name)
        cls.video = cls.root / "recording.webm"
        made = run(
            "ffmpeg", "-v", "error", "-f", "lavfi", "-i", "testsrc=size=400x300:rate=25:duration=6",
            "-c:v", "libvpx", "-b:v", "1M", cls.video,
        )
        assert made.returncode == 0, made.stderr

    @classmethod
    def tearDownClass(cls) -> None:
        cls._tmp.cleanup()

    def test_gif_keeps_real_speed_segments_and_shortens_the_sped_up_one(self) -> None:
        gif = self.root / "speed.gif"
        result = run(MAKE_GIF, self.video, gif, "--segments", "0-1,1-5@4,5-end")
        self.assertEqual(result.returncode, 0, result.stderr)
        info = probe(gif)
        self.assertAlmostEqual(info["duration"], 1 + 4 / 4 + 1, delta=0.25)
        self.assertEqual((info["width"], info["height"]), (400, 300))

    def test_gif_reports_where_each_segment_starts_in_the_gif(self) -> None:
        gif = self.root / "timeline.gif"
        result = run(MAKE_GIF, self.video, gif, "--segments", "0-1,1-5@4,5-end")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("0-1 starts at 0.00s", result.stdout)
        self.assertIn("1-5@4 starts at 1.00s", result.stdout)
        self.assertIn("5-end starts at 2.00s", result.stdout)

    def test_gif_is_scaled_to_the_requested_width_keeping_the_aspect(self) -> None:
        gif = self.root / "scaled.gif"
        result = run(MAKE_GIF, self.video, gif, "--width", "200")
        self.assertEqual(result.returncode, 0, result.stderr)
        info = probe(gif)
        self.assertEqual((info["width"], info["height"]), (200, 150))
        self.assertAlmostEqual(info["duration"], 6, delta=0.25)

    def test_malformed_segment_is_rejected_before_running_ffmpeg(self) -> None:
        gif = self.root / "bad.gif"
        result = run(MAKE_GIF, self.video, gif, "--segments", "0-1,oops")
        self.assertEqual(result.returncode, 2)
        self.assertIn("oops", result.stderr)
        self.assertFalse(gif.exists())

    def test_contact_sheet_lays_frames_out_in_a_grid(self) -> None:
        sheet = self.root / "sheet.png"
        result = run(CONTACT_SHEET, self.video, sheet, "0.5", "1.5", "2.5", "3.5", "4.5", "--cols", "3")
        self.assertEqual(result.returncode, 0, result.stderr)
        info = probe(sheet)
        self.assertEqual((info["width"], info["height"]), (3 * 400, 2 * 300))


if __name__ == "__main__":
    unittest.main()
