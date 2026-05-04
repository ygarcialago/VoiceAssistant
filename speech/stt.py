import queue
import sounddevice as sd
import json

from vosk import Model, KaldiRecognizer

MODEL_PATH = "models/vosk-model-small-es-0.42"

q = queue.Queue()

def callback(indata, frames, time, status):
    q.put(bytes(indata))

class STT:
    def __init__(self):
        self.model = Model(MODEL_PATH)
        self.recognizer = KaldiRecognizer(self.model, 16000)

    def listen(self):
        with sd.RawInputStream(
            samplerate=16000,
            blocksize=8000,
            dtype="int16",
            channels=1,
            callback=callback
        ):
            print("Escuchando...")

            while True:
                data = q.get()

                if self.recognizer.AcceptWaveform(data):
                    result = json.loads(
                        self.recognizer.Result()
                    )

                    text = result.get("text", "")
                    return text