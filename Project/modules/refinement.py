from transformers import BartForConditionalGeneration, BartTokenizer

class RefinementModel:
    def __init__(self):
        self.model = BartForConditionalGeneration.from_pretrained("facebook/bart-base")
        self.tokenizer = BartTokenizer.from_pretrained("facebook/bart-base")

    def refine_text(self, text):
        inputs = self.tokenizer(text, return_tensors="pt", truncation=True)
        summary_ids = self.model.generate(inputs['input_ids'], max_length=100)

        return self.tokenizer.decode(summary_ids[0], skip_special_tokens=True)