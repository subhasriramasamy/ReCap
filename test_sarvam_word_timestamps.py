
import os
from pathlib import Path
from dotenv import load_dotenv
from sarvamai import SarvamAI

# Load API key
project_root = Path(__file__).resolve().parent
load_dotenv(project_root / ".env")

api_key = os.getenv("SARVAM_API_KEY")

if not api_key:
    raise ValueError("SARVAM_API_KEY is not set.")

client = SarvamAI(
    api_subscription_key=api_key
)

audio_path = project_root / "input" / "videotam.wav"

print("========== SARVAM WORD TIMESTAMPS ==========")

with open(audio_path, "rb") as audio_file:

    response = client.speech_to_text.transcribe(
        file=audio_file,
        model="saaras:v4",
        language_code="ta-IN",
        mode="codemix",
        timestamp_granularity="word"
    )

print("\nTranscript:")
print(response.transcript)

print("\nLanguage:")
print(response.language_code)

print("\nWord-level timestamps:\n")

for word in response.words:
    print(
        f"{word.start:.2f}s → "
        f"{word.end:.2f}s : "
        f"{word.text}"
    )

print("\nTotal timestamp entries:", len(response.words))
