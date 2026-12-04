import contextlib
import io
import os
import tempfile
import unittest
from unittest.mock import patch

from core import transcriber


class FakeAudioPiece:
    def export(self, path, format):
        with open(path, "wb"):
            pass


class FakeAudio:
    def __len__(self):
        return 51_000

    def __getitem__(self, item):
        return FakeAudioPiece()


class TranscriberTests(unittest.TestCase):
    def test_transcribe_all_returns_combined_chunk_transcripts(self):
        with patch.object(
            transcriber, "transcribe_chunk", side_effect=["hello", "world"]
        ):
            result = transcriber.transcribe_all(["first.wav", "second.wav"])

        self.assertEqual(result, "hello world")

    def test_sarvam_piece_count_and_transcript(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            chunk_path = os.path.join(temp_dir, "chunk.wav")

            with (
                patch.object(transcriber, "SARVAM_API_KEY", "test-key"),
                patch.object(
                    transcriber,
                    "SARVAM_PIECE_SECONDS",
                    25,
                ),
                patch.object(
                    transcriber,
                    "_send_to_sarvam",
                    side_effect=["one", "two", "three"],
                ) as send_to_sarvam,
                patch.object(
                    transcriber.AudioSegment,
                    "from_wav",
                    return_value=FakeAudio(),
                ),
                contextlib.redirect_stdout(io.StringIO()) as output,
            ):
                result = transcriber.transcribe_chunk_sarvam(chunk_path)

        self.assertEqual(result, "one two three")
        self.assertEqual(send_to_sarvam.call_count, 3)
        self.assertIn("Transcribing piece 1/3", output.getvalue())


if __name__ == "__main__":
    unittest.main()
