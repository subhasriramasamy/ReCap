from src.transcription import Transcriber
from src.translation import Translator
from src.subtitles import SubtitleGenerator


video_path = "input/video.mp4"


# -------------------------
# Transcription
# -------------------------

print("Transcribing video...")

transcriber = Transcriber()

transcript, info = transcriber.transcribe(video_path)

print("Detected language:", info.language)


# -------------------------
# Translation
# -------------------------

print("Translating transcript...")

translator = Translator()

translated_transcript = translator.translate_transcript(
    transcript,
    source_language="eng_Latn",
    target_language="tam_Taml"
)


# -------------------------
# Subtitle generation
# -------------------------

print("Generating subtitles...")

subtitle_generator = SubtitleGenerator(
    "output/tamil_subtitles.srt"
)

subtitle_path = subtitle_generator.generate(
    translated_transcript
)


print("\nSubtitle file created:")
print(subtitle_path)