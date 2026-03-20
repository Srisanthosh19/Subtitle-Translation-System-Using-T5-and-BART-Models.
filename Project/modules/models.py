import whisper
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

def load_models():
    whisper_model = whisper.load_model("small")
    t5_model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-base")
    tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-base")

    return whisper_model, t5_model, tokenizer