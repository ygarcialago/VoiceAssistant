from speech.stt import STT
import os

stt = STT()

while True:
    text = stt.listen()

    print("Has dicho:", text)

    if "abre el navegador" in text:
        os.system("start chrome")