
import os
import shutil
from pathlib import Path

APP_NAME = "HydroReminder"

APP_DATA_DIR = Path(
    os.environ.get("LOCALAPPDATA", str(Path.home()))
) / APP_NAME

APP_DATA_DIR.mkdir(parents=True, exist_ok=True)

DB_PATH = APP_DATA_DIR / "water.db"
CONFIG_PATH = APP_DATA_DIR / "config.json"

# Migrate existing user data
PROJECT_DIR = Path(__file__).resolve().parent

for filename in ["water.db", "config.json"]:

    old_path = PROJECT_DIR / filename
    new_path = APP_DATA_DIR / filename

    if old_path.exists() and not new_path.exists():
        shutil.copy2(old_path, new_path)


if __name__ == "__main__":
    print("Application data directory:", APP_DATA_DIR)
    print("Database path:", DB_PATH)
    print("Configuration path:", CONFIG_PATH)
