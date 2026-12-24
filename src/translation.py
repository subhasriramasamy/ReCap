from transformers import AutoTokenizer, AutoModelForSeq2SeqLM


class Translator:
    def __init__(self, model_name="facebook/nllb-200-distilled-600M"):
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

    def translate_text(self, text, source_language, target_language):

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

        translated_text = self.tokenizer.batch_decode(
            translated_tokens,
            skip_special_tokens=True
        )[0]

        return translated_text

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