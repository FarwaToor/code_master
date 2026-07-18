#downloader.py
import uuid
import yt_dlp

from app.config import DOWNLOAD_DIR


def download_youtube_audio(url: str) -> dict:
    video_id = str(uuid.uuid4())
    output_template = str(DOWNLOAD_DIR / f"{video_id}.%(ext)s")

    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": output_template,
        "noplaylist": True,
        "quiet": False,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        downloaded_file = ydl.prepare_filename(info)

    return {
        "video_id": video_id,
        "title": info.get("title", "Untitled Video"),
        "source_url": url,
        "downloaded_path": downloaded_file,
    }