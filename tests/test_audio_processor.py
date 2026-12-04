import os
import tempfile
import unittest
from unittest.mock import patch

from utlis import audio_processor


class AudioProcessorTests(unittest.TestCase):
    def test_youtube_download_requires_audio_and_returns_wav_path(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            wav_path = os.path.join(temp_dir, "meeting.wav")

            class FakeYoutubeDL:
                options = None

                def __init__(self, options):
                    FakeYoutubeDL.options = options

                def __enter__(self):
                    return self

                def __exit__(self, *_):
                    return False

                def extract_info(self, url, download):
                    with open(wav_path, "wb"):
                        pass
                    return {"ext": "webm"}

                def prepare_filename(self, info):
                    return os.path.join(temp_dir, "meeting.webm")

            with (
                patch.object(audio_processor, "DOWNLOAD_DIR", temp_dir),
                patch.object(audio_processor.yt_dlp, "YoutubeDL", FakeYoutubeDL),
            ):
                result = audio_processor.download_youtube_audio(
                    "https://www.youtube.com/watch?v=example"
                )

        self.assertIn("acodec!=none", FakeYoutubeDL.options["format"])
        self.assertEqual(result, wav_path)


if __name__ == "__main__":
    unittest.main()
