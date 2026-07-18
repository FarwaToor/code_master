#session.py
from app.pipeline import process_video
from app.rag import ask_question


class SmartTutorSession:
    def __init__(self):
        self.video_id = None
        self.video_info = None

    def load_video(self, url: str) -> dict:
        self.video_info = process_video(url)
        self.video_id = self.video_info["video_id"]
        return self.video_info

    def ask(self, question: str) -> dict:
        if not self.video_id:
            raise ValueError("No video has been processed yet.")
        return ask_question(self.video_id, question)