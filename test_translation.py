from src.translation import Translator


translator = Translator()

text = "நான் கோயம்புத்தூரில் படித்திருக்கிறேன்."

translated = translator.translate_text(
    text,
    source_language="tam_Taml",
    target_language="eng_Latn"
)

print("Original:")
print(text)

print("\nTranslated:")
print(translated)