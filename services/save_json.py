import os
import json

from config import OUTPUT_JSON


def save_json(data):

    os.makedirs("output", exist_ok=True)

    with open(OUTPUT_JSON, "w") as f:

        json.dump(data, f, indent=4)

    return OUTPUT_JSON