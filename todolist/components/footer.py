import streamlit as st
from datetime import datetime

def render_footer():
    """
    Renders a unified footer at the bottom of the pages.
    Includes copyright, system technologies used, and licensing.
    """
    year = datetime.now().year
    footer_html = f"""
    <div class="footer-text">
        © {year} <b>SmartCampusAI</b> Portal • Developed with Python, Streamlit & Custom Glassmorphism CSS.<br/>
        <span style="font-size: 0.7rem; color: #334155; margin-top: 4px; display: inline-block;">
            Production Ready System • Local Database Protection Enabled
        </span>
    </div>
    """
    st.markdown(footer_html, unsafe_allow_html=True)
