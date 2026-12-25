
from src.sarvam_transcription import SarvamTranscriber
from src.sentence_grouping import SentenceGrouper

audio_path = "input/videotam.wav"

transcriber = SarvamTranscriber()
transcript, response = transcriber.transcribe(audio_path)

grouper = SentenceGrouper()

sentences = grouper.group_sentences(transcript)

print("\n========== IMPROVED SENTENCE GROUPING ==========")

for index, sentence in enumerate(sentences, start=1):

    print(f"\nSentence {index}")

    print(
        f"{sentence['start']:.2f}s → "
        f"{sentence['end']:.2f}s"
    )

    print(sentence["text"])

print("\nTotal sentences:", len(sentences))
