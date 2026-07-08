from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from storygen.generator import generate_story
from storygen.models import StoryConfig


class GeneratorTest(unittest.TestCase):
    def test_mock_generation_writes_required_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            config = StoryConfig(
                title="Dai Dao Truong Sinh",
                genre="tien-hiep",
                premise="Mot thieu nien nhat duoc ngoc bai co.",
                chapters=3,
                chapter_range="2-4",
                provider="mock",
                model="mock",
                output=tmp,
            )
            result = generate_story(config, overwrite=True)

            arc_file = Path(result["arc_file"])
            chapters_file = Path(result["chapters_file"])
            self.assertTrue(arc_file.exists())
            self.assertTrue(chapters_file.exists())
            self.assertIn("Prompt tao anh", arc_file.read_text(encoding="utf-8"))
            self.assertIn("## Chuong 1:", chapters_file.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
