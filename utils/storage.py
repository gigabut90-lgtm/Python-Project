import json
from pathlib import Path

from models.user import User

DATA_FILE = Path(__file__).parent.parent / "data" / "data.json"


def save_data():
    data = [user.to_dict() for user in User.all_users]
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


def load_data():
    try:
        with open(DATA_FILE) as file:
            for user_data in json.load(file):
                User.from_dict(user_data)
    except FileNotFoundError:
        pass  # first run: nothing saved yet
    except (ValueError, KeyError):
        raise ValueError("data.json is damaged.")