import streamlit as st
from utils.session import init_session_state
from utils.helpers import load_css_with_background, validate_email, is_email_unique
from utils.auth import update_user_profile
from components.sidebar import render_sidebar
from components.navbar import render_navbar
from components.cards import render_profile_card
from components.footer import render_footer

# Initialize settings and sessions
init_session_state()

# Secure routing check
if not st.session_state.logged_in:
    st.switch_page("pages/login.py")

st.set_page_config(
    page_title="My Profile - SmartCampusAI",
    page_icon="👤",
    layout="wide"
)

# Load styling
load_css_with_background("assets/styles.css", "assets/background.jpg")

# Render side and navigation bars
render_sidebar("profile")
render_navbar("User Profile")

# Layout distribution
col_card, col_form = st.columns([1.1, 1.8])

with col_card:
    # Render static user details with avatar
    render_profile_card(
        name=st.session_state.user_name,
        email=st.session_state.user_email,
        username=st.session_state.username,
        created_at=st.session_state.created_at
    )

with col_form:
    st.markdown("<h3 style='margin-bottom: 20px;'>Edit Profile Details</h3>", unsafe_allow_html=True)
    
    with st.form("edit_profile_form"):
        # Form inputs initialized with session state values
        edit_name = st.text_input("Full Name", value=st.session_state.user_name)
        edit_email = st.text_input("Email Address", value=st.session_state.user_email)
        
        # Non-editable username field
        st.text_input("Username (Cannot be changed)", value=st.session_state.username, disabled=True)
        
        st.markdown("<div style='height: 15px;'></div>", unsafe_allow_html=True)
        
        submit_btn = st.form_submit_button("Update Profile Information")
        
        if submit_btn:
            # Edit validation
            if not edit_name.strip() or not edit_email.strip():
                st.error("Fields cannot be empty.")
            elif not validate_email(edit_email.strip()):
                st.error("Invalid email format.")
            elif not is_email_unique(edit_email.strip(), exclude_email=st.session_state.user_email):
                st.error("This email is already registered to another account.")
            else:
                success = update_user_profile(
                    username=st.session_state.username,
                    new_name=edit_name.strip(),
                    new_email=edit_email.strip()
                )
                if success:
                    st.success("Profile details updated successfully!")
                    st.rerun()
                else:
                    st.error("Failed to update database profile. Please try again.")

# Renders footer
render_footer()
