import re
import streamlit as st
from utils.database import load_json, USERS_FILE

def validate_email(email: str) -> bool:
    """Validates the structure of an email address."""
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(pattern, email))

def validate_password(password: str) -> tuple[bool, str]:
    """
    Validates that a password is strong:
    - Minimum 8 characters
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one number
    - At least one special character
    Returns (is_strong, error_message)
    """
    if len(password) < 8:
        return False, "Password must be at least 8 characters long."
    if not re.search(r"[a-z]", password):
        return False, "Password must contain at least one lowercase letter."
    if not re.search(r"[A-Z]", password):
        return False, "Password must contain at least one uppercase letter."
    if not re.search(r"\d", password):
        return False, "Password must contain at least one digit."
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False, "Password must contain at least one special character (e.g. !, @, #, $, %)."
    return True, ""

def is_username_unique(username: str, exclude_username: str = None) -> bool:
    """Returns True if the username is not taken, case-insensitive."""
    if exclude_username and username.lower() == exclude_username.lower():
        return True
    data = load_json(USERS_FILE)
    if not data or "users" not in data:
        return True
    for user in data["users"]:
        if user["username"].lower() == username.lower():
            return False
    return True

def is_email_unique(email: str, exclude_email: str = None) -> bool:
    """Returns True if the email is not taken, case-insensitive."""
    if exclude_email and email.lower() == exclude_email.lower():
        return True
    data = load_json(USERS_FILE)
    if not data or "users" not in data:
        return True
    for user in data["users"]:
        if user["email"].lower() == email.lower():
            return False
    return True

import base64
import os

def load_css_with_background(file_path: str, bg_image_path: str):
    """Loads a CSS file, encodes the background image as base64, replaces the placeholder, and injects it."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            css_content = f.read()
            
        theme = st.session_state.get("theme", "Dark Mode")
        
        if theme == "Light Mode":
            # Dynamic light-theme overrides appended to base rules
            bg_style = "linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%)"
            css_content += """
            [data-testid="stAppViewContainer"] {
                color: #0f172a !important;
            }
            .glass-card {
                background: rgba(255, 255, 255, 0.8) !important;
                border: 1px solid rgba(0, 0, 0, 0.06) !important;
                box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.05) !important;
            }
            .card-title {
                color: #475569 !important;
            }
            .card-value {
                color: #0f172a !important;
            }
            .card-description {
                color: #64748b !important;
            }
            .profile-value {
                color: #0f172a !important;
            }
            .profile-avatar {
                background: #f3e8ff !important;
                color: #7e22ce !important;
                border-color: #7e22ce !important;
            }
            .profile-label {
                color: #64748b !important;
            }
            .header-title {
                background: linear-gradient(135deg, #6b21a8 0%, #c084fc 100%) !important;
                -webkit-background-clip: text !important;
                -webkit-text-fill-color: transparent !important;
            }
            .header-status {
                background: rgba(126, 34, 206, 0.08) !important;
                color: #7e22ce !important;
                border-color: rgba(126, 34, 206, 0.2) !important;
            }
            /* Force general widgets texts */
            .stMarkdown, p, span, li, ul, label, h3, h2, h1, h4 {
                color: #1e293b !important;
            }
            [data-testid="stForm"] {
                background: rgba(255, 255, 255, 0.9) !important;
                border: 1px solid rgba(0, 0, 0, 0.06) !important;
                box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.05) !important;
            }
            """
        else:
            bg_style = "linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%)"
            if os.path.exists(bg_image_path):
                try:
                    with open(bg_image_path, "rb") as image_file:
                        encoded_string = base64.b64encode(image_file.read()).decode()
                    bg_style = f"linear-gradient(135deg, rgba(15, 23, 42, 0.9) 0%, rgba(30, 27, 75, 0.9) 100%), url(data:image/jpeg;base64,{encoded_string})"
                except Exception:
                    pass
                
        css_content = css_content.replace("{{BG_STYLE_VALUE}}", bg_style)
        st.markdown(f"<style>{css_content}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass
