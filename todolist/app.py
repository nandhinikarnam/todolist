import streamlit as st
from utils.database import create_database
from utils.session import init_session_state
from utils.helpers import load_css_with_background

# 1. Setup Streamlit Page Configuration
st.set_page_config(
    page_title="SmartCampusAI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Automatically Create JSON Databases if missing
create_database()

# 3. Initialize Streamlit Session States
init_session_state()

# 4. Inject global styling and dynamic background image
load_css_with_background("assets/styles.css", "assets/background.jpg")

# 5. Route traffic based on session login status
if not st.session_state.logged_in:
    st.switch_page("pages/login.py")
else:
    st.switch_page("pages/dashboard.py")
