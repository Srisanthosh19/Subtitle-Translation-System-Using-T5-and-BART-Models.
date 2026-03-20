from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
from googletrans import Translator

class TranslationModel:
    def __init__(self):
        self.model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-base")
        self.tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-base")
        self.translator = Translator()

    def translate(self, text, target_language):
        try:
            input_text = f"translate to {target_language}: {text}"
            inputs = self.tokenizer.encode(input_text, return_tensors="pt")

            outputs = self.model.generate(inputs, max_length=256)
            result = self.tokenizer.decode(outputs[0], skip_special_tokens=True)

            return result if result.strip() else self.translator.translate(text, dest=target_language).text

        except:
            return self.translator.translate(text, dest=target_language).text