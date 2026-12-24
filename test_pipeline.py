from src.transcription import Transcriber
from src.translation import Translator
from src.subtitles import SubtitleGenerator
from src.video_processing import VideoProcessor


video_path = "input/videotam.mp4"


# ==================================================
# 1. TRANSCRIPTION
# ==================================================

print("\n========== TRANSCRIPTION ==========")

transcriber = Transcriber()

transcript, info = transcriber.transcribe(video_path)

print("Detected language:", info.language)

print("\nTamil Transcript:\n")

for segment in transcript:
    print(
        f"{segment['start']:.2f}s → "
        f"{segment['end']:.2f}s : "
        f"{segment['text']}"
    )


# ==================================================
# 2. TRANSLATION
# ==================================================

print("\n========== TRANSLATION ==========")

translator = Translator()

translated_transcript = translator.translate_transcript(
    transcript,
    source_language="tam_Taml",
    target_language="eng_Latn"
)

print("\nEnglish Translation:\n")

for segment in translated_transcript:
    print(
        f"{segment['start']:.2f}s → "
        f"{segment['end']:.2f}s : "
        f"{segment['text']}"
    )


# ==================================================
# 3. GENERATE ENGLISH SUBTITLES
# ==================================================

print("\n========== SUBTITLE GENERATION ==========")

subtitle_generator = SubtitleGenerator(
    "output/english_subtitles.srt"
)

subtitle_path = subtitle_generator.generate(
    translated_transcript
)

print("English subtitles created:")
print(subtitle_path)


# ==================================================
# 4. ADD SUBTITLES TO VIDEO
# ==================================================

print("\n========== VIDEO PROCESSING ==========")

processor = VideoProcessor()

output_video = processor.add_subtitles(
    video_path,
    subtitle_path,
    "output/recap_tamil_to_english.mp4"
)


# ==================================================
# COMPLETE
# ==================================================

print("\n============================================")
print("           ReCap COMPLETED!")
print("============================================")
print("Input video :", video_path)
print("Subtitle    :", subtitle_path)
print("Output video:", output_video)
print("============================================")