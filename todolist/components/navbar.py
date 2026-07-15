import streamlit as st

def render_navbar(page_title: str):
    """
    Renders a premium top navigation bar with dynamic page titles,
    connection statuses, and logged-in user badges.
    """
    status_indicator = "🟢 API Ready" if os_api_key_set() else "🟡 Offline Mode"
    
    navbar_html = f"""
    <div class="header-container">
        <div>
            <h1 class="header-title">{page_title}</h1>
        </div>
        <div style="display: flex; gap: 12px; align-items: center;">
            <span class="header-status">{status_indicator}</span>
            <span style="font-size: 0.85rem; color: #94a3b8; background: rgba(255,255,255,0.04); padding: 5px 14px; border-radius: 20px; border: 1px solid rgba(255,255,255,0.08); font-weight: 500;">
                👤 {st.session_state.get("user_name", "Student")}
            </span>
        </div>
    </div>
    """
    st.markdown(navbar_html, unsafe_allow_html=True)

def os_api_key_set() -> bool:
    """Helper to check if a valid API key is set in environments."""
    import os
    key = os.getenv("OPENAI_API_KEY")
    return bool(key and key.strip() != "" and key != "your_api_key_here")
