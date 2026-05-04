import os
from .normalize import detect_app, normalize, detect_action

def build_intent(text):
    text = normalize(text)

    action = detect_action(text)
    app = detect_app(text)

    if not action or not app:
        return None

    return str(action) + " " + str(app)


def execute(intent):
    os.system(intent)