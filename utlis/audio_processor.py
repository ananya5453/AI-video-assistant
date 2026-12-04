import os
import shutil

import yt_dlp

FFMPEG_LOCATION = os.environ.get("FFMPEG_LOCATION")
if not FFMPEG_LOCATION:
    ffmpeg_path = shutil.which("ffmpeg")
    if not ffmpeg_path:
        candidates = [
            os.path.expandvars(
                r"%LOCALAPPDATA%\Microsoft\WinGet\Packages"
            )
        ]
        for package_dir in candidates:
            if os.path.isdir(package_dir):
                for root, _, files in os.walk(package_dir):
                    if "ffmpeg.exe" in files:
                        ffmpeg_path = os.path.join(root, "ffmpeg.exe")
                        break
                if ffmpeg_path:
                    break
    if ffmpeg_path:
        FFMPEG_LOCATION = os.path.dirname(ffmpeg_path)

if FFMPEG_LOCATION:
    os.environ["PATH"] = FFMPEG_LOCATION + os.pathsep + os.environ.get("PATH", "")

from pydub import AudioSegment

if FFMPEG_LOCATION:
    AudioSegment.converter = os.path.join(FFMPEG_LOCATION, "ffmpeg.exe")
    AudioSegment.ffprobe = os.path.join(FFMPEG_LOCATION, "ffprobe.exe")

DOWNLOAD_DIR = "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

def download_youtube_audio(url :str) ->str:
    output_path = os.path.join(DOWNLOAD_DIR, "%(title)s.%(ext)s")
    ydl_opts = {
        "format": "bestaudio[acodec!=none]/best[acodec!=none]",
        "outtmpl": output_path,
        "restrictfilenames": True,
        "ffmpeg_location": FFMPEG_LOCATION,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "wav",
                "preferredquality": "192",
            }
        ],
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        downloaded_path = ydl.prepare_filename(info)
        wav_path = os.path.splitext(downloaded_path)[0] + ".wav"

    if not os.path.isfile(wav_path):
        raise FileNotFoundError(
            f"YouTube audio conversion finished without creating the expected WAV file: {wav_path}"
        )
    return wav_path

def convert_to_wav(input_path: str) -> str:
    """convert any audio/video file to WAV format using pydub"""
    output_path = os.path.splitext(input_path)[0] + "_converted.wav"
    audio = AudioSegment.from_file(input_path) #audiosegment automatically decides whichtype of file it is.
    audio = audio.set_channels(1).set_frame_rate(16000) #16khz
    audio.export(output_path, format="wav")
    return output_path


def chunk_audio(wav_path : str , chunk_minutes : int = 10) -> list:
    audio = AudioSegment.from_wav(wav_path)
    chunk_ms = chunk_minutes * 60 * 1000

    chunks = []

    for i, start in enumerate(range(0, len(audio),chunk_ms)): #start,stop,steps
        chunk = audio[start : start + chunk_ms] 
        chunk_path = f"{wav_path}_chunk_{i}.wav"
        chunk.export(chunk_path , format = "wav")

        chunks.append(chunk_path)

    return chunks

def process_input(source : str) -> list:
    if source.startswith("http://") or source.startswith("https://"):
        print("detected youtube URL. Downloading audio...")
        wav_path = download_youtube_audio(source)
    else:
        print("Detected local file. converting to wav...")
        wav_path = convert_to_wav(source)

    print("chunking audio...")
    chunks = chunk_audio(wav_path)
    print(f"audio ready - {len(chunks)} chunk(s) created.")
    return chunks 

