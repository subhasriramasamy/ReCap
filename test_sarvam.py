
from src.sarvam_transcription import SarvamTranscriber

audio_path = "input/videotam.wav"

transcriber = SarvamTranscriber()

transcript, response = transcriber.transcribe(audio_path)

print("========== RECAP SARVAM TRANSCRIPTION ==========")

print("\nTranscript:\n")

for segment in transcript:
    print(
        f"{segment['start']:.2f}s → "
        f"{segment['end']:.2f}s : "
        f"{segment['text']}"
    )

print("\nTotal timestamp entries:", len(transcript))
