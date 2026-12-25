import unittest
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
from unittest.mock import patch

loader = SourceFileLoader("ytgrab", str(Path(__file__).with_name("ytgrab")))
ytgrab = module_from_spec(spec_from_loader("ytgrab", loader))
loader.exec_module(ytgrab)

ID = "jNQXAC9IVRw"


class VideoIdTests(unittest.TestCase):
    def test_accepts_video_links(self):
        for link in (
            f"https://www.youtube.com/watch?v={ID}",
            f"https://www.youtube.com/watch?v={ID}&list=PL123&t=5s",
            f"https://m.youtube.com/watch?v={ID}",
            f"https://music.youtube.com/watch?v={ID}",
            f"https://youtu.be/{ID}?si=abc",
            f"youtube.com/shorts/{ID}",
            f"https://www.youtube.com/live/{ID}",
            f"  'https://youtu.be/{ID}'  ",
        ):
            with self.subTest(link):
                self.assertEqual(ytgrab.video_id(link), ID)

    def test_rejects_everything_else(self):
        for link in (
            "", "hello", "--exec=ls", "https://[bad",
            "https://www.youtube.com/playlist?list=PL123",
            "https://www.youtube.com/@someone",
            f"https://notyoutube.com/watch?v={ID}",
            f"https://youtube.com.evil.example/watch?v={ID}",
            f"file://youtu.be/{ID}",
        ):
            with self.subTest(link):
                self.assertIsNone(ytgrab.video_id(link))


class AskFormatTests(unittest.TestCase):
    def test_answers(self):
        for answer, expected in (("1", "mp3"), ("MP3", "mp3"), ("2", "mp4"), (" mp4 ", "mp4")):
            with self.subTest(answer), patch("builtins.input", return_value=answer):
                self.assertEqual(ytgrab.ask_format(), expected)

    def test_asks_again_after_a_bad_answer(self):
        with patch("builtins.input", side_effect=["", "wav", "2"]), patch("builtins.print"):
            self.assertEqual(ytgrab.ask_format(), "mp4")


if __name__ == "__main__":
    unittest.main()
