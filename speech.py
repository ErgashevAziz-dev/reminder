import whisper

model = whisper.load_model("base")

def voice_to_text(path):
    result = model.transcribe(path, language="uz")
    return result["text"]
