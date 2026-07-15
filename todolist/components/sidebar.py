import streamlit as st
import os
from streamlit_option_menu import option_menu
from utils.auth import logout

def render_sidebar(current_page: str):
    """
    Renders a unified custom navigation sidebar.
    Uses option-menu to switch pages and tabs.
    """
    with st.sidebar:
        # Load app logo
        logo_path = "assets/logo.png"
        if os.path.exists(logo_path):
            st.image(logo_path, width=80)
            
        st.markdown("<h2 style='color: #f8fafc; font-weight: 700; margin-top: 10px; margin-bottom: 0px;'>SmartCampusAI</h2>", unsafe_allow_html=True)
        st.markdown(f"<p style='color: #94a3b8; font-size: 0.85rem; margin-top: 0px;'>Logged in as: <b>{st.session_state.get('user_name', 'Student')}</b></p>", unsafe_allow_html=True)
        st.markdown("<hr style='border: 0; border-top: 1px solid rgba(255,255,255,0.08); margin: 15px 0;'>", unsafe_allow_html=True)
        
        # Configure menu choices and icons
        options = ["Dashboard", "AI Assistant", "Profile", "Settings", "Logout"]
        icons = ["grid-fill", "chat-square-text-fill", "person-badge-fill", "sliders2", "box-arrow-right"]
        
        # Calculate selected index based on state
        default_index = 0
        if current_page == "dashboard":
            if st.session_state.get("active_tab") == "AI Assistant":
                default_index = 1
            else:
                default_index = 0
        elif current_page == "profile":
            default_index = 2
        elif current_page == "settings":
            default_index = 3
            
        # Draw custom stylized navigation menu
        selected = option_menu(
            menu_title=None,
            options=options,
            icons=icons,
            menu_icon="cast",
            default_index=default_index,
            styles={
                "container": {"padding": "0!important", "background-color": "transparent"},
                "icon": {"color": "#a855f7", "font-size": "16px"}, 
                "nav-link": {
                    "font-size": "14px", 
                    "text-align": "left", 
                    "margin": "4px 0px", 
                    "color": "#94a3b8", 
                    "border-radius": "8px",
                    "transition": "all 0.2s ease"
                },
                "nav-link-selected": {
                    "background-color": "rgba(168, 85, 247, 0.15)", 
                    "color": "#f8fafc",
                    "border-left": "3px solid #a855f7", 
                    "font-weight": "600"
                },
            }
        )
        
        # Decorative sidebar footer
        st.markdown(
            "<div style='position: absolute; bottom: 15px; font-size: 0.75rem; color: #475569;'>"
            "SmartCampusAI v1.0.0<br/>Secure Local JSON Storage"
            "</div>", 
            unsafe_allow_html=True
        )

    # Perform routing actions based on user selection
    if selected == "Dashboard":
        st.session_state.active_tab = "Dashboard"
        if current_page != "dashboard":
            st.switch_page("pages/dashboard.py")
    elif selected == "AI Assistant":
        st.session_state.active_tab = "AI Assistant"
        if current_page != "dashboard":
            st.switch_page("pages/dashboard.py")
    elif selected == "Profile":
        if current_page != "profile":
            st.switch_page("pages/profile.py")
    elif selected == "Settings":
        if current_page != "settings":
            st.switch_page("pages/settings.py")
    elif selected == "Logout":
        logout()
