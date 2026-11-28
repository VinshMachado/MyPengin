import sounddevice as sd
import queue
import json
from vosk import Model, KaldiRecognizer

model = Model("vosk-model-en-us-0.22-lgraph")
rec = KaldiRecognizer(model, 16000)

audio_queue = queue.Queue()

def callback(indata, frames, time, status):
    audio_queue.put(bytes(indata))

print("Listening...")

with sd.RawInputStream(
    samplerate=16000,
    blocksize=8000,
    dtype="int16",
    channels=1,
    callback=callback
):
    while True:
        data = audio_queue.get()

        if rec.AcceptWaveform(data):
            result = json.loads(rec.Result())
            text = result.get("text", "")

            if text:
                print("You said:", text)

                if "exit" in text:
                    break