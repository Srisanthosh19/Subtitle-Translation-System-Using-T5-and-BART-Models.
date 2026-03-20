import whisper

class TranscriptionModel:
    def __init__(self):
        self.model = whisper.load_model("small")

    def transcribe_audio(self, audio_path):
        result = self.model.transcribe(audio_path)
        return result["segments"]