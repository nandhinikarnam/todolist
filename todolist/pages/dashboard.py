import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta
from utils.session import init_session_state
from utils.helpers import load_css_with_background
from utils.database import load_history, save_history
from utils.api import query_ai_stream
from components.sidebar import render_sidebar
from components.navbar import render_navbar
from components.cards import metric_card, render_activity_item
from components.footer import render_footer

# 1. Initialize session states
init_session_state()

# 2. Redirect if not logged in
if not st.session_state.logged_in:
    st.switch_page("pages/login.py")

st.set_page_config(
    page_title="Dashboard - SmartCampusAI",
    page_icon="⚡",
    layout="wide"
)

# 3. Inject CSS styling
load_css_with_background("assets/styles.css", "assets/background.jpg")

# 4. Render Sidebar (passing 'dashboard' to keep option menu in sync)
render_sidebar("dashboard")

# Get user chat history
username = st.session_state.username
history = load_history(username)
questions_count = len(history)

# ----------------------------------------------------
# TAB 1: DASHBOARD STATS VIEW
# ----------------------------------------------------
if st.session_state.active_tab == "Dashboard":
    render_navbar("Campus Dashboard")
    
    # Welcome Banner
    st.markdown(
        f"""
        <div style="margin-bottom: 25px;">
            <h2 style="margin-bottom: 5px; font-weight: 600;">Welcome back, {st.session_state.user_name}! 🚀</h2>
            <p style="color: #64748b; font-size: 0.95rem; margin-top: 0px;">
                Here is your campus statistics overview and recent AI activity log.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # 1. Metric Cards Grid
    col_m1, col_m2, col_m3, col_m4 = st.columns(4)
    with col_m1:
        metric_card("Total Queries", str(questions_count), "AI conversations saved", icon="💬", color="purple")
    with col_m2:
        metric_card("AI Model", st.session_state.model_name, "Configured in Settings", icon="🧠", color="blue")
    with col_m3:
        status_val = "Active" if st.session_state.notifications else "Muted"
        metric_card("Alerts Status", status_val, "System notifications", icon="🔔", color="pink")
    with col_m4:
        metric_card("Completeness", "100%", "Profile setup status", icon="⚡", color="green")
        
    st.markdown("<div style='height: 15px;'></div>", unsafe_allow_html=True)
    
    # 2. Main Section Grid (Charts + Quick Actions vs Recent Activity)
    col_left, col_right = st.columns([1.8, 1.2])
    
    with col_left:
        st.markdown("<h3>AI Integration Metrics</h3>", unsafe_allow_html=True)
        
        # Build usage data for Plotly Chart
        dates = []
        counts = []
        
        # Gather date strings
        if history:
            df_history = pd.DataFrame(history)
            # Parse 'time' field into just dates
            df_history['date'] = df_history['time'].apply(lambda x: x.split(" ")[0])
            daily_counts = df_history.groupby('date').size().reset_index(name='count')
            
            # Convert to list
            dates = daily_counts['date'].tolist()
            counts = daily_counts['count'].tolist()
            chart_title = "My Daily AI Queries (Actual)"
        else:
            # Fallback to dummy data for nice visuals on first run
            today = datetime.now()
            dates = [(today - timedelta(days=i)).strftime("%Y-%m-%d") for i in range(4, -1, -1)]
            counts = [2, 5, 3, 7, 4]
            chart_title = "Platform Utilization Trend (Demo Data)"
            
        chart_df = pd.DataFrame({
            "Date": dates,
            "Questions": counts
        })
        
        # Plotly Line Chart
        fig = px.area(
            chart_df,
            x="Date",
            y="Questions",
            title=chart_title,
            labels={"Questions": "Questions Asked"},
            template="plotly_dark",
            color_discrete_sequence=["#a855f7"]
        )
        
        # Card style wrap for chart
        fig.update_layout(
            paper_bgcolor='rgba(30, 41, 59, 0.4)',
            plot_bgcolor='rgba(0,0,0,0)',
            margin=dict(l=20, r=20, t=40, b=20),
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)')
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Quick actions
        st.markdown("<h3 style='margin-top: 25px;'>Quick Actions</h3>", unsafe_allow_html=True)
        col_qa1, col_qa2, col_qa3 = st.columns(3)
        with col_qa1:
            if st.button("💬 Chat with AI", use_container_width=True):
                st.session_state.active_tab = "AI Assistant"
                st.rerun()
        with col_qa2:
            if st.button("👤 Edit My Profile", use_container_width=True):
                st.switch_page("pages/profile.py")
        with col_qa3:
            if st.button("⚙️ Manage Settings", use_container_width=True):
                st.switch_page("pages/settings.py")
                
    with col_right:
        st.markdown("<h3>Recent Activity Logs</h3>", unsafe_allow_html=True)
        
        # Activity Box Card
        st.markdown('<div class="glass-card" style="padding: 15px; min-height: 380px;">', unsafe_allow_html=True)
        
        if not history:
            st.info("No recent AI assistant activity found. Go to the AI Assistant tab to start a conversation!")
        else:
            # Display last 5 questions
            for chat in reversed(history[-5:]):
                render_activity_item(
                    title=chat["question"],
                    subtitle=chat["answer"][:100] + "..." if len(chat["answer"]) > 100 else chat["answer"],
                    timestamp=chat["time"],
                    icon="🤖"
                )
        st.markdown('</div>', unsafe_allow_html=True)

# ----------------------------------------------------
# TAB 2: AI CHAT ASSISTANT VIEW
# ----------------------------------------------------
elif st.session_state.active_tab == "AI Assistant":
    render_navbar("AI Chat Assistant")
    
    st.markdown(
        """
        <div style="margin-bottom: 20px;">
            <p style="color: #64748b; font-size: 0.95rem; margin-top: 0px;">
                Ask queries about schedules, assignments, campus guidance, or generic questions.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Suggestive prompts list
    suggestive_prompts = [
        "📚 Create a weekly study schedule",
        "🗺️ Help me draft a campus navigation guide",
        "🧪 Outline steps for a research proposal"
    ]
    
    # Display prompt suggestions as pill buttons
    col_p1, col_p2, col_p3 = st.columns(3)
    clicked_prompt = None
    with col_p1:
        if st.button(suggestive_prompts[0], use_container_width=True):
            clicked_prompt = suggestive_prompts[0][2:] # strip icon
    with col_p2:
        if st.button(suggestive_prompts[1], use_container_width=True):
            clicked_prompt = suggestive_prompts[1][2:]
    with col_p3:
        if st.button(suggestive_prompts[2], use_container_width=True):
            clicked_prompt = suggestive_prompts[2][2:]
            
    st.markdown("<hr style='border: 0; border-top: 1px solid rgba(255,255,255,0.06); margin: 15px 0;'>", unsafe_allow_html=True)
    
    # 1. Chat Logs Container
    # Filter chats only related to this user
    for chat in history:
        with st.chat_message("user"):
            st.markdown(chat["question"])
        with st.chat_message("assistant"):
            st.markdown(chat["answer"])
            
    # 2. Capture Chat Inputs
    # Support suggestions clicked or manual chat input
    user_query = st.chat_input("Enter your campus query here...")
    
    # Override if sugestive prompt clicked
    if clicked_prompt:
        user_query = clicked_prompt
        
    if user_query:
        # Render user prompt immediately
        with st.chat_message("user"):
            st.markdown(user_query)
            
        # Render assistant response streaming container
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            
            # Fetch stream responses
            response_generator = query_ai_stream(
                prompt=user_query,
                model=st.session_state.model_name,
                chat_history=history
            )
            
            # Stream response in placeholder
            full_response = ""
            for chunk in response_generator:
                full_response += chunk
                response_placeholder.markdown(full_response + "▌")
            # Set final value without cursor block
            response_placeholder.markdown(full_response)
            
            # Save interaction in history.json
            save_history(
                username=username,
                question=user_query,
                answer=full_response
            )
            
            # Rerun page state to append log and synchronize recent activities
            st.rerun()

# Global page footer
render_footer()
