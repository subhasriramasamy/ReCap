from src.transcription import Transcriber


video_path = video_path = "input/videotam.mp4"

transcriber = Transcriber()

transcript, info = transcriber.transcribe(video_path)

print("Detected language:", info.language)
print("Confidence:", info.language_probability)

for segment in transcript:
    print(
        f"{segment['start']:.2f}s → "
        f"{segment['end']:.2f}s"
    )
    print(segment["text"])
    print()