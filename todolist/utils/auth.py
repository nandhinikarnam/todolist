import streamlit as st
import bcrypt
from utils.database import authenticate_user, load_user_settings, USERS_FILE, load_json, save_json

def hash_password(password: str) -> str:
    """Hashes a password string using bcrypt and returns it as a UTF-8 string."""
    salt = bcrypt.gensalt(rounds=12)
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')

def check_password(password: str, hashed: str) -> bool:
    """Verifies a plaintext password against a stored bcrypt hash."""
    try:
        return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
    except Exception:
        return False

def login(username_or_email, password):
    """
    Attempts to login the user.
    If successful, initializes the session state with user data and settings.
    Returns True on success, False on failure.
    """
    # Authenticate via database
    # Passing check_password as the callback so database doesn't need to know about bcrypt directly
    user = authenticate_user(
        username_or_email,
        lambda hashed: check_password(password, hashed)
    )
    
    if user:
        st.session_state.logged_in = True
        st.session_state.user_id = user["id"]
        st.session_state.username = user["username"]
        st.session_state.user_name = user["name"]
        st.session_state.user_email = user["email"]
        st.session_state.created_at = user["created_at"]
        
        # Load and apply settings
        settings = load_user_settings(user["username"])
        st.session_state.theme = settings.get("theme", "Dark Mode")
        st.session_state.model_name = settings.get("model", "gpt-4o-mini")
        st.session_state.notifications = settings.get("notifications", True)
        return True
    
    return False

def logout():
    """Logs out the user and clears all user-related session states."""
    st.session_state.logged_in = False
    st.session_state.user_id = None
    st.session_state.username = None
    st.session_state.user_name = None
    st.session_state.user_email = None
    st.session_state.created_at = None
    st.session_state.theme = "Dark Mode"
    st.session_state.model_name = "gpt-4o-mini"
    st.session_state.notifications = True
    
    # Force switch to login page
    st.switch_page("pages/login.py")

def update_user_profile(username, new_name, new_email):
    """Updates user information in users.json and session state. Returns True if updated."""
    data = load_json(USERS_FILE)
    if not data or "users" not in data:
        return False
        
    updated = False
    for user in data["users"]:
        if user["username"] == username:
            user["name"] = new_name
            user["email"] = new_email
            updated = True
            break
            
    if updated and save_json(USERS_FILE, data):
        # Update current session state
        st.session_state.user_name = new_name
        st.session_state.user_email = new_email
        return True
    return False
