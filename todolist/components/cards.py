import streamlit as st

def metric_card(title: str, value: str, description: str, icon: str = "📊", color: str = "purple"):
    """
    Renders a glassmorphic dashboard metric card using custom HTML.
    Supports purple, blue, pink, and green themes.
    """
    card_html = f"""
    <div class="glass-card card-{color}">
        <div class="card-header">
            <span class="card-icon">{icon}</span>
            <span class="card-title">{title}</span>
        </div>
        <div class="card-value">{value}</div>
        <div class="card-description">{description}</div>
    </div>
    """
    st.markdown(card_html, unsafe_allow_html=True)

def render_profile_card(name: str, email: str, username: str, created_at: str):
    """
    Renders an aesthetic profile details card with dynamic letter-avatar generation.
    """
    # Create name initials for avatar icon
    parts = name.strip().split(" ")
    initials = ""
    if len(parts) >= 2:
        initials = parts[0][0].upper() + parts[-1][0].upper()
    elif len(parts) == 1 and parts[0]:
        initials = parts[0][0].upper()
    else:
        initials = "ST"
        
    card_html = f"""
    <div class="glass-card card-purple" style="padding-top: 35px; padding-bottom: 35px;">
        <div class="profile-img-container">
            <div class="profile-avatar">{initials}</div>
        </div>
        <h3 style="color: #f8fafc; text-align: center; margin-bottom: 2px; margin-top: 10px;">{name}</h3>
        <p style="color: #c084fc; text-align: center; font-weight: 500; font-size: 0.9rem; margin-top: 0px; margin-bottom: 25px;">@{username}</p>
        
        <div style="border-top: 1px solid rgba(255,255,255,0.06); padding-top: 20px; margin-top: 15px;">
            <div class="profile-label">EMAIL ADDRESS</div>
            <div class="profile-value">{email}</div>
            
            <div class="profile-label">ACCOUNT CREATED</div>
            <div class="profile-value">{created_at}</div>
            
            <div class="profile-label">SYSTEM RANK</div>
            <div class="profile-value" style="color: #a855f7;">Campus Innovator</div>
        </div>
    </div>
    """
    st.markdown(card_html, unsafe_allow_html=True)

def render_activity_item(title: str, subtitle: str, timestamp: str, icon: str = "📝"):
    """Renders a single activity row styled inline."""
    item_html = f"""
    <div style="display: flex; gap: 12px; align-items: start; padding: 12px 0; border-bottom: 1px solid rgba(255,255,255,0.04);">
        <div style="background: rgba(255,255,255,0.05); padding: 8px; border-radius: 10px; font-size: 1.1rem; line-height: 1;">
            {icon}
        </div>
        <div style="flex: 1;">
            <div style="font-size: 0.9rem; color: #f1f5f9; font-weight: 500;">{title}</div>
            <div style="font-size: 0.78rem; color: #64748b; margin-top: 2px;">{subtitle}</div>
        </div>
        <div style="font-size: 0.75rem; color: #475569; padding-top: 4px;">
            {timestamp}
        </div>
    </div>
    """
    st.markdown(item_html, unsafe_allow_html=True)
