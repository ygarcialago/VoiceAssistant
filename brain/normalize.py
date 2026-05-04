import json

with open("memory/actions.json", "r") as f:
    ACTIONS = json.load(f)

with open("memory/apps.json", "r") as f:
    APPS = json.load(f)

def normalize(text):
    return text.lower().strip()

def detect_action(text):
    for action, aliases in ACTIONS.items():
        for alias in aliases:
            if alias in text:
                return action
    return None

def detect_app(text):
    for app, aliases in APPS.items():
        for alias in aliases:
            if alias in text:
                return app
    return None