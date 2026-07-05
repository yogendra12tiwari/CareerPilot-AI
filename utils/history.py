import json
import os


HISTORY_FILE = "data/history.json"


def save_history(data):

    if os.path.exists(HISTORY_FILE):

        with open(HISTORY_FILE, "r") as file:
            history = json.load(file)

    else:

        history = []

    history.append(data)

    with open(HISTORY_FILE, "w") as file:
        json.dump(history, file, indent=4)


def load_history():

    if os.path.exists(HISTORY_FILE):

        with open(HISTORY_FILE, "r") as file:
            return json.load(file)

    return []