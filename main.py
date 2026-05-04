from brain.normalize import normalize
from brain.intent import build_intent, execute

from speech.stt import STT
import os

stt = STT()

while True:
    text = stt.listen()

    text = normalize(text)
    
    print("Has dicho:", text)

    intent = build_intent(text)
    if intent:
        print("Ejecutando:", intent)
        execute(intent)
    else:
        print("No se ha detectado ninguna acción.")    