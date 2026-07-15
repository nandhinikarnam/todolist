import os
import json
from datetime import datetime
import threading

DB_DIR = "database"
USERS_FILE = os.path.join(DB_DIR, "users.json")
HISTORY_FILE = os.path.join(DB_DIR, "history.json")
SETTINGS_FILE = os.path.join(DB_DIR, "settings.json")

# Simple lock to handle concurrent writes in Streamlit's multi-threaded environment
db_lock = threading.Lock()

def load_json(file_path):
    """Loads a JSON file and returns its content. Returns empty dict or list if file empty or corrupted."""
    if not os.path.exists(file_path):
        return None
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        # Gracefully handle corrupted files by returning defaults
        if "users.json" in file_path:
            return {"users": []}
        elif "history.json" in file_path:
            return {"history": []}
        elif "settings.json" in file_path:
            return {"settings": {}}
        return {}

def save_json(file_path, data):
    """Saves data to a JSON file atomically using a temporary file to avoid data loss."""
    with db_lock:
        try:
            # Ensure folder exists
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            temp_file = f"{file_path}.tmp"
            with open(temp_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            # Replace file atomically
            if os.path.exists(file_path):
                os.remove(file_path)
            os.rename(temp_file, file_path)
            return True
        except IOError as e:
            print(f"Error saving to {file_path}: {e}")
            if os.path.exists(temp_file):
                try:
                    os.remove(temp_file)
                except OSError:
                    pass
            return False

def create_database():
    """Checks and creates JSON files if they do not exist."""
    os.makedirs(DB_DIR, exist_ok=True)
    
    if not os.path.exists(USERS_FILE):
        save_json(USERS_FILE, {"users": []})
        
    if not os.path.exists(HISTORY_FILE):
        save_json(HISTORY_FILE, {"history": []})
        
    if not os.path.exists(SETTINGS_FILE):
        save_json(SETTINGS_FILE, {"settings": {}})

def add_user(name, email, username, password):
    """Adds a new user to users.json. Assumes password is already hashed. Returns user dictionary if success, else None."""
    # Ensure database exists
    create_database()
    
    data = load_json(USERS_FILE)
    if not data or "users" not in data:
        data = {"users": []}
        
    # Generate unique user ID
    users = data["users"]
    new_id = max([u["id"] for u in users]) + 1 if users else 1
    
    new_user = {
        "id": new_id,
        "name": name,
        "email": email,
        "username": username,
        "password": password, # Hashed password passed from auth wrapper
        "created_at": datetime.now().strftime("%Y-%m-%d")
    }
    
    users.append(new_user)
    if save_json(USERS_FILE, data):
        # Automatically create default settings for this user
        save_user_settings(username, {
            "theme": "Dark Mode",
            "model": "gpt-4o-mini",
            "notifications": True
        })
        return new_user
    return None

def authenticate_user(username_or_email, password_check_callback):
    """
    Finds a user by username or email.
    Passes the retrieved user hashed password to password_check_callback to verify credentials.
    Returns the user data dictionary if successful, else None.
    """
    create_database()
    data = load_json(USERS_FILE)
    if not data or "users" not in data:
        return None
        
    for user in data["users"]:
        if user["username"].lower() == username_or_email.lower() or user["email"].lower() == username_or_email.lower():
            if password_check_callback(user["password"]):
                return user
    return None

def save_history(username, question, answer):
    """Saves a single Q&A interaction to history.json."""
    create_database()
    data = load_json(HISTORY_FILE)
    if not data or "history" not in data:
        data = {"history": []}
        
    new_chat = {
        "username": username,
        "question": question,
        "answer": answer,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    
    data["history"].append(new_chat)
    save_json(HISTORY_FILE, data)
    return new_chat

def load_history(username):
    """Loads all chat histories for a specific user."""
    create_database()
    data = load_json(HISTORY_FILE)
    if not data or "history" not in data:
        return []
    return [chat for chat in data["history"] if chat["username"] == username]

def load_user_settings(username):
    """Loads settings for a specific user. Returns defaults if not set."""
    create_database()
    data = load_json(SETTINGS_FILE)
    default_settings = {
        "theme": "Dark Mode",
        "model": "gpt-4o-mini",
        "notifications": True
    }
    if not data or "settings" not in data:
        return default_settings
        
    return data["settings"].get(username, default_settings)

def save_user_settings(username, settings):
    """Saves user-specific settings to settings.json."""
    create_database()
    data = load_json(SETTINGS_FILE)
    if not data or "settings" not in data:
        data = {"settings": {}}
        
    data["settings"][username] = settings
    return save_json(SETTINGS_FILE, data)
