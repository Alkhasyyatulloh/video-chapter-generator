import unittest
from video_chapter_generator import parse_chapters, format_chapters
class T(unittest.TestCase):
    def test_chapters(self):
        out, warnings = format_chapters(parse_chapters("0 Intro\n90 Main topic\n1:05:00 Finale\n"))
        self.assertIn("0:00 Intro", out); self.assertIn("1:30 Main topic", out)
        self.assertIn("1:05:00 Finale", out); self.assertEqual(warnings, [])
if __name__ == "__main__": unittest.main()
