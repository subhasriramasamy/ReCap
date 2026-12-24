import os
from sarvamai import SarvamAI


class SarvamTranscriber:

    def __init__(self):

        api_key = os.getenv("SARVAM_API_KEY")

        if not api_key:
            raise ValueError(
                "SARVAM_API_KEY is not set."
            )

        self.client = SarvamAI(
            api_subscription_key=api_key
        )

    def transcribe(self, audio_path):

        with open(audio_path, "rb") as audio_file:

            response = self.client.speech_to_text.transcribe(
                file=audio_file,
                model="saaras:v3",
                language_code="ta-IN",
                mode="codemix",
                with_timestamps=True
            )

        transcript = []

        for text, start, end in zip(
            response.timestamps.words,
            response.timestamps.start_time_seconds,
            response.timestamps.end_time_seconds
        ):

            transcript.append({
                "start": start,
                "end": end,
                "text": text.strip()
            })

        return transcript, response