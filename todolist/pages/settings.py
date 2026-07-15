import streamlit as st
from utils.session import init_session_state
from utils.helpers import load_css_with_background
from utils.database import save_user_settings, load_user_settings
from utils.auth import logout
from components.sidebar import render_sidebar
from components.navbar import render_navbar
from components.footer import render_footer

# Initialize settings and sessions
init_session_state()

# Route security check
if not st.session_state.logged_in:
    st.switch_page("pages/login.py")

st.set_page_config(
    page_title="Settings - SmartCampusAI",
    page_icon="⚙️",
    layout="wide"
)

# Load global CSS
load_css_with_background("assets/styles.css", "assets/background.jpg")

# Render UI components
render_sidebar("settings")
render_navbar("System Settings")

# Content layout
col1, col2 = st.columns([2, 1.2])

with col1:
    st.markdown("<h3 style='margin-bottom: 20px;'>Preferences Configuration</h3>", unsafe_allow_html=True)
    
    # Settings form
    with st.form("settings_form"):
        # 1. Theme Configuration
        current_theme = st.session_state.theme
        theme_options = ["Dark Mode", "Light Mode"]
        theme_index = theme_options.index(current_theme) if current_theme in theme_options else 0
        selected_theme = st.selectbox(
            "Interface Display Theme",
            options=theme_options,
            index=theme_index,
            help="Switch between Dark Mode (glowing neon) and Light Mode (clean high-contrast)."
        )
        
        # 2. Model Selection
        current_model = st.session_state.model_name
        model_options = ["gpt-4o-mini", "gpt-4o", "gpt-3.5-turbo"]
        model_index = model_options.index(current_model) if current_model in model_options else 0
        selected_model = st.selectbox(
            "Primary LLM Model Selection",
            options=model_options,
            index=model_index,
            help="Select the AI brain for the Chat Assistant. (Requires valid API key)"
        )
        
        # 3. Notification Toggle
        selected_notifications = st.toggle(
            "Enable Portal Notifications",
            value=st.session_state.notifications,
            help="Receive push alerts and announcement banners in the campus dashboard."
        )
        
        st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)
        
        # Save Button
        save_btn = st.form_submit_button("Save Preferences")
        
        if save_btn:
            settings_payload = {
                "theme": selected_theme,
                "model": selected_model,
                "notifications": selected_notifications
            }
            # Save to JSON
            if save_user_settings(st.session_state.username, settings_payload):
                st.session_state.theme = selected_theme
                st.session_state.model_name = selected_model
                st.session_state.notifications = selected_notifications
                st.success("Settings updated successfully!")
                st.rerun()
            else:
                st.error("Could not save settings. Please try again.")

with col2:
    st.markdown("<h3 style='margin-bottom: 20px;'>Account Management</h3>", unsafe_allow_html=True)
    
    # Account status box
    st.markdown(
        f"""
        <div class="glass-card card-purple">
            <h4>Session Diagnostics</h4>
            <p style="font-size: 0.85rem; color: #94a3b8; margin-bottom: 15px;">
                User: <b>{st.session_state.username}</b><br/>
                API Model: <code>{st.session_state.model_name}</code><br/>
                Theme: <code>{st.session_state.theme}</code><br/>
                Notifications: <code>{'ON' if st.session_state.notifications else 'OFF'}</code>
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
    
    # Fast Logout
    if st.button("Logout of Session", type="primary", use_container_width=True):
        logout()

# Render footer
render_footer()
