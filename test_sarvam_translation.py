from src.sarvam_transcription import SarvamTranscriber
from src.sentence_grouping import SentenceGrouper
from src.translation import Translator, NLLBTranslator

audio_path = "input/videotam.wav"

# 1. Transcription
transcriber = SarvamTranscriber()
transcript, response = transcriber.transcribe(audio_path)

# 2. Sentence grouping
grouper = SentenceGrouper()
sentences = grouper.group_sentences(transcript)

# 3. Mayura translation
mayura = Translator()

mayura_results = mayura.translate_transcript(
    sentences,
    source_language="tam_Taml",
    target_language="eng_Latn"
)

# 4. NLLB translation
nllb = NLLBTranslator()

nllb_results = nllb.translate_transcript(
    sentences,
    source_language="tam_Taml",
    target_language="eng_Latn"
)

# 5. Compare results
print("\n========== TRANSLATION COMPARISON ==========")

for i in range(len(sentences)):

    print(f"\nSentence {i + 1}")
    print("Tamil :", sentences[i]["text"])
    print("Mayura:", mayura_results[i]["text"])
    print("NLLB  :", nllb_results[i]["text"])