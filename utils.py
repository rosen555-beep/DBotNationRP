import json
import os
from datetime import datetime

DATA_FILE = 'nations.json'

def load_data():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w') as f:
            json.dump({}, f)
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def get_user(user_id):
    return load_data().get(str(user_id))

def update_user(user_id, user_data):
    data = load_data()
    data[str(user_id)] = user_data
    save_data(data)

def has_used_newday(last_date):
    return last_date == datetime.utcnow().strftime('%Y-%m-%d')
