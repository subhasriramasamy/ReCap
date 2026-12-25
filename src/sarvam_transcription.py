
import os
from pathlib import Path
from dotenv import load_dotenv
from sarvamai import SarvamAI


class SarvamTranscriber:

    def __init__(self):

        # Load API key from project root
        project_root = Path(__file__).resolve().parent.parent
        load_dotenv(project_root / ".env")

        api_key = os.getenv("SARVAM_API_KEY")

        if not api_key:
            raise ValueError("SARVAM_API_KEY is not set.")

        self.client = SarvamAI(
            api_subscription_key=api_key
        )

    def transcribe(self, audio_path):

        with open(audio_path, "rb") as audio_file:

            response = self.client.speech_to_text.transcribe(
                file=audio_file,
                model="saaras:v4",
                language_code="ta-IN",
                mode="codemix",
                timestamp_granularity="word"
            )

        transcript = []

        for word in response.words:

            transcript.append({
                "start": word.start,
                "end": word.end,
                "text": word.text.strip()
            })

        return transcript, response
