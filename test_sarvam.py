import os
from sarvamai import SarvamAI

audio_path = "input/videotam.wav"

api_key = os.getenv("SARVAM_API_KEY")

if not api_key:
    raise ValueError("SARVAM_API_KEY is not set.")

client = SarvamAI(
    api_subscription_key=api_key
)

print("========== SARVAM ASR ==========")

with open(audio_path, "rb") as audio_file:
    response = client.speech_to_text.transcribe(
        file=audio_file,
        model="saaras:v3",
        language_code="ta-IN",
        mode="codemix",
        with_timestamps=True
    )

print("\nTranscript:")
print(response.transcript)

print("\nLanguage:")
print(response.language_code)

print("\nTimestamps:")
print(response.timestamps)