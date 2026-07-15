import streamlit as st
import os
from utils.session import init_session_state
from utils.helpers import load_css_with_background, validate_email, validate_password, is_username_unique, is_email_unique
from utils.auth import hash_password, login
from utils.database import add_user

# Initialize settings and sessions
init_session_state()

# Route if already logged in
if st.session_state.logged_in:
    st.switch_page("pages/dashboard.py")

st.set_page_config(
    page_title="Register - SmartCampusAI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Inject custom styling
load_css_with_background("assets/styles.css", "assets/background.jpg")

col1, col2, col3 = st.columns([1, 1.8, 1])

with col2:
    st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)
    
    logo_path = "assets/logo.png"
    if os.path.exists(logo_path):
        st.image(logo_path, width=80)
        
    st.markdown(
        "<div style='text-align: center; margin-bottom: 20px;'>"
        "<h2 style='color: #f8fafc; font-weight: 700; margin-bottom: 0px;'>Create Account</h2>"
        "<p style='color: #94a3b8; font-size: 0.95rem; margin-top: 5px;'>Join the AI-powered Smart Campus</p>"
        "</div>",
        unsafe_allow_html=True
    )
    
    # Registration Form
    with st.form("register_form", clear_on_submit=False):
        name = st.text_input("Full Name", placeholder="e.g. John Doe")
        email = st.text_input("Email Address", placeholder="e.g. john@example.com")
        username = st.text_input("Username", placeholder="Choose a unique username (alphanumeric)")
        
        # Passwords
        col_p1, col_p2 = st.columns(2)
        with col_p1:
            password = st.text_input("Password", type="password", placeholder="At least 8 characters")
        with col_p2:
            confirm_password = st.text_input("Confirm Password", type="password", placeholder="Repeat your password")
            
        st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
        
        submit_btn = st.form_submit_button("Sign Up")
        
        if submit_btn:
            # Inputs validation
            if not name.strip() or not email.strip() or not username.strip() or not password or not confirm_password:
                st.error("All fields are required. Please fill in the full form.")
            elif not validate_email(email):
                st.error("Invalid email format. Please check your email.")
            elif not is_email_unique(email):
                st.error("This email is already registered.")
            elif not is_username_unique(username):
                st.error("This username is already taken. Please choose another one.")
            elif password != confirm_password:
                st.error("Passwords do not match.")
            else:
                is_strong, strength_err = validate_password(password)
                if not is_strong:
                    st.error(strength_err)
                else:
                    # Proceed with user creation
                    hashed_pw = hash_password(password)
                    new_user = add_user(name.strip(), email.strip(), username.strip(), hashed_pw)
                    if new_user:
                        st.success("Account created successfully! Auto-logging you in...")
                        # Auto login
                        login(username, password)
                        st.rerun()
                    else:
                        st.error("An error occurred while saving user data. Please try again.")
                        
    # Navigation to login
    st.markdown(
        "<p style='text-align: center; color: #94a3b8; font-size: 0.9rem; margin-top: 15px;'>"
        "Already have an account? "
        "</p>", 
        unsafe_allow_html=True
    )
    if st.button("Log In to Existing Account", use_container_width=True):
        st.switch_page("pages/login.py")
