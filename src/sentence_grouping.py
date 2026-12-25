
class SentenceGrouper:

    def __init__(
        self,
        pause_threshold=0.8,
        max_duration=7.0,
        max_words=18
    ):
        self.pause_threshold = pause_threshold
        self.max_duration = max_duration
        self.max_words = max_words

    def group_sentences(self, transcript):

        sentences = []
        current_words = []

        sentence_endings = (".", "!", "?", "।")

        for word in transcript:

            if not current_words:
                current_words.append(word)
                continue

            previous_word = current_words[-1]

            pause = word["start"] - previous_word["end"]

            current_duration = (
                previous_word["end"] - current_words[0]["start"]
            )

            current_text = previous_word["text"].strip()

            should_split = (
                pause >= self.pause_threshold
                or current_duration >= self.max_duration
                or len(current_words) >= self.max_words
                or current_text.endswith(sentence_endings)
            )

            if should_split:

                sentences.append(self._create_sentence(current_words))
                current_words = []

            current_words.append(word)

        if current_words:
            sentences.append(self._create_sentence(current_words))

        return sentences

    def _create_sentence(self, words):

        return {
            "start": words[0]["start"],
            "end": words[-1]["end"],
            "text": " ".join(
                word["text"] for word in words
            )
        }
