
import json
from pathlib import Path

from paths import CONFIG_PATH

CONFIG_FILE = CONFIG_PATH

DEFAULT_SETTINGS = {
    "reminder_interval": 120,
    "daily_goal": 2000,
    "glass_amount": 250,
    "snooze_interval": 10
}


def save_settings(settings):
    with open(CONFIG_FILE, "w") as file:
        json.dump(settings, file, indent=4)


def load_settings():
    if not CONFIG_FILE.exists():
        save_settings(DEFAULT_SETTINGS)
        return DEFAULT_SETTINGS.copy()

    with open(CONFIG_FILE, "r") as file:
        settings = json.load(file)

    return settings


if __name__ == "__main__":
    settings = load_settings()

    print("HydroReminder Settings")
    print("----------------------")

    for key, value in settings.items():
        print(f"{key}: {value}")
