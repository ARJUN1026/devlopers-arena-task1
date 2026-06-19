"""Shared utility functions for CLI, validation, files, and dates."""
import os
import json
import csv
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
BACKUP_DIR = DATA_DIR / "backups"
DATA_DIR.mkdir(exist_ok=True)
BACKUP_DIR.mkdir(exist_ok=True)


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def pause(message="Press Enter to continue..."):
    input(f"\n{message}")


def print_header(title):
    print("=" * 42)
    print(title.center(42))
    print("=" * 42)
    print()


def now_string():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_menu_choice(prompt, minimum, maximum):
    while True:
        try:
            choice = int(input(prompt).strip())
            if minimum <= choice <= maximum:
                return choice
            print(f"Please enter a number from {minimum} to {maximum}.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def get_float(prompt):
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def read_json(path, default):
    path = Path(path)
    try:
        if not path.exists():
            return default
        with path.open("r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError) as e:
        print(f"Warning: Could not read {path.name}: {e}")
        return default


def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def write_csv(path, rows, fieldnames):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def safe_filename(name):
    invalid = '<>:"/\\|?*'
    cleaned = ''.join('_' if ch in invalid else ch for ch in name).strip()
    return cleaned or "untitled"
