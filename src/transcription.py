from faster_whisper import WhisperModel


class Transcriber:

    def __init__(self, model_size="medium"):

        self.model = WhisperModel(
            model_size,
            device="cpu",
            compute_type="int8"
        )

    def transcribe(self, video_path):

        segments, info = self.model.transcribe(
            video_path,
            language="ta",
            task="transcribe",
            vad_filter=True,
            condition_on_previous_text=False,
            beam_size=5,
            temperature=0
        )

        segments = list(segments)

        transcript = []

        for segment in segments:
            transcript.append({
                "start": segment.start,
                "end": segment.end,
                "text": segment.text.strip()
            })

        return transcript, info