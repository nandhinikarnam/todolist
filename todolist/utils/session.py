import streamlit as st

def init_session_state():
    """Initializes standard session state keys if they do not exist."""
    defaults = {
        "logged_in": False,
        "user_id": None,
        "username": None,
        "user_name": None,
        "user_email": None,
        "created_at": None,
        "theme": "Dark Mode",
        "model_name": "gpt-4o-mini",
        "notifications": True,
        "active_tab": "Dashboard",  # Tracks visual tab on dashboard page (Dashboard stats vs. AI Assistant)
        "chat_input_key": 0 # Used to reset chat input if necessary
    }
    
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value
