import streamlit as st
import os
from utils.session import init_session_state
from utils.helpers import load_css_with_background
from utils.auth import login

# Initialize settings and sessions
init_session_state()

# Route if already logged in
if st.session_state.logged_in:
    st.switch_page("pages/dashboard.py")

st.set_page_config(
    page_title="Login - SmartCampusAI",
    page_icon="🔑",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Inject custom styling
load_css_with_background("assets/styles.css", "assets/background.jpg")

# Center layout using columns
col1, col2, col3 = st.columns([1, 1.8, 1])

with col2:
    # Header area
    st.markdown("<div style='height: 40px;'></div>", unsafe_allow_html=True)
    
    logo_path = "assets/logo.png"
    if os.path.exists(logo_path):
        # Center logo
        st.image(logo_path, width=90)
        
    st.markdown(
        "<div style='text-align: center; margin-bottom: 25px;'>"
        "<h2 style='color: #f8fafc; font-weight: 700; margin-bottom: 0px;'>Welcome Back</h2>"
        "<p style='color: #94a3b8; font-size: 0.95rem; margin-top: 5px;'>Access the SmartCampusAI Portal</p>"
        "</div>",
        unsafe_allow_html=True
    )
    
    # Form Container
    with st.form("login_form", clear_on_submit=False):
        # Username or Email
        username_or_email = st.text_input("Username or Email", placeholder="e.g. john or john@example.com")
        
        # Password options
        show_password = st.checkbox("Show password", value=False)
        password_type = "default" if show_password else "password"
        password = st.text_input("Password", type=password_type, placeholder="Enter your password")
        
        # Remember me checkbox
        remember_me = st.checkbox("Remember session", value=True)
        
        st.markdown("<div style='height: 15px;'></div>", unsafe_allow_html=True)
        
        # Submit button
        submit_btn = st.form_submit_button("Sign In")
        
        if submit_btn:
            if not username_or_email.strip() or not password.strip():
                st.error("Please fill in all the fields.")
            else:
                success = login(username_or_email, password)
                if success:
                    st.success("Successfully logged in! Redirecting...")
                    st.rerun()
                else:
                    st.error("Invalid username/email or password.")
                    
    # Registration trigger
    st.markdown(
        "<p style='text-align: center; color: #94a3b8; font-size: 0.9rem; margin-top: 25px;'>"
        "New to SmartCampus? "
        "</p>", 
        unsafe_allow_html=True
    )
    
    # Render Register link button cleanly
    if st.button("Create an Account", use_container_width=True):
        st.switch_page("pages/register.py")
