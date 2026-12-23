import json
from datetime import datetime
from pathlib import Path

from .models import Student

BASE = Path(__file__).resolve().parent.parent / "data"
DATA_FILE = BASE / "students.json"
LOG_FILE = BASE / "activity.log"


def load():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            records = json.load(f)
        students = {r["sid"]: Student(**r) for r in records}
    except FileNotFoundError:
        return {}
    except (json.JSONDecodeError, KeyError, TypeError):
        backup = DATA_FILE.with_suffix(".bak")
        DATA_FILE.replace(backup)
        print(f"Data file was damaged. It was saved as {backup.name}.")
        return {}
    else:
        return students
    finally:
        BASE.mkdir(exist_ok=True)


def save(students, action):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump([s.to_dict() for s in students.values()], f, indent=2)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} - {action}\n")


def read_log():
    """Generator: yields one log line at a time."""
    if LOG_FILE.exists():
        with open(LOG_FILE, encoding="utf-8") as f:
            for line in f:
                yield line.rstrip()
