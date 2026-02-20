import json
import os
from limits import LIMITES_MB

CONFIG_FILE = "config.json"

def load_limits():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return LIMITES_MB.copy()

def save_limits(limits):
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(limits, f, indent=4)