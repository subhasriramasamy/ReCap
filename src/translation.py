
import os
from pathlib import Path
from dotenv import load_dotenv
from sarvamai import SarvamAI


class Translator:

    def __init__(self, model="mayura:v1"):

        project_root = Path(__file__).resolve().parent.parent
        load_dotenv(project_root / ".env")

        api_key = os.getenv("SARVAM_API_KEY")

        if not api_key:
            raise ValueError("SARVAM_API_KEY is not set.")

        self.client = SarvamAI(
            api_subscription_key=api_key
        )

        self.model = model

    def _convert_language_code(self, language_code):

        language_map = {
            "tam_Taml": "ta-IN",
            "eng_Latn": "en-IN",
            "ta": "ta-IN",
            "en": "en-IN"
        }

        return language_map.get(
            language_code,
            language_code
        )

    def translate_text(
        self,
        text,
        source_language,
        target_language
    ):

        response = self.client.text.translate(
            input=text,
            source_language_code=self._convert_language_code(
                source_language
            ),
            target_language_code=self._convert_language_code(
                target_language
            ),
            model=self.model,
            mode="modern-colloquial"
        )

        return response.translated_text.strip()

    def translate_transcript(
        self,
        transcript,
        source_language,
        target_language
    ):

        translated_transcript = []

        for segment in transcript:

            translated_text = self.translate_text(
                segment["text"],
                source_language,
                target_language
            )

            translated_transcript.append({
                "start": segment["start"],
                "end": segment["end"],
                "text": translated_text
            })

        return translated_transcript


class NLLBTranslator:

    def __init__(
        self,
        model_name="facebook/nllb-200-distilled-600M"
    ):

        from transformers import (
            AutoTokenizer,
            AutoModelForSeq2SeqLM
        )

        self.tokenizer = AutoTokenizer.from_pretrained(
            model_name
        )

        self.model = AutoModelForSeq2SeqLM.from_pretrained(
            model_name
        )

    def translate_text(
        self,
        text,
        source_language,
        target_language
    ):

        self.tokenizer.src_lang = source_language

        inputs = self.tokenizer(
            text,
            return_tensors="pt",
            padding=True,
            truncation=True
        )

        translated_tokens = self.model.generate(
            **inputs,
            forced_bos_token_id=self.tokenizer.convert_tokens_to_ids(
                target_language
            )
        )

        return self.tokenizer.batch_decode(
            translated_tokens,
            skip_special_tokens=True
        )[0]

    def translate_transcript(
        self,
        transcript,
        source_language,
        target_language
    ):

        translated_transcript = []

        for segment in transcript:

            translated_text = self.translate_text(
                segment["text"],
                source_language,
                target_language
            )

            translated_transcript.append({
                "start": segment["start"],
                "end": segment["end"],
                "text": translated_text
            })

        return translated_transcript
