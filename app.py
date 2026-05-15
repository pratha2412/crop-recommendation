"""
AI-Based Smart Irrigation and Crop Recommendation System
Main Application File
Handles authentication, navigation, and page routing
"""

import streamlit as st
import sys
import os

# Configure page settings
st.set_page_config(
    page_title="Smart Irrigation System",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply custom CSS
def load_css():
    """Load custom CSS styling"""
    try:
        with open('assets/style.css', 'r') as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
    except FileNotFoundError:
        pass

load_css()

# Initialize session state for authentication
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False

if 'username' not in st.session_state:
    st.session_state.username = ''

if 'current_page' not in st.session_state:
    st.session_state.current_page = '📊 Dashboard'


def login_page():
    """
    Render the login page
    """
    st.markdown("""
    <div class='login-container'>
        <div class='login-card'>
            <h1 style='text-align: center; color: #00ff88;'>🌾 Smart Irrigation System</h1>
            <p style='text-align: center; color: #a0a0a0; margin-bottom: 30px;'>
                AI-Based Crop Recommendation & Irrigation Control
            </p>
            
            <h2 style='text-align: center; color: #ffffff; margin-bottom: 20px;'>Login</h2>
    """, unsafe_allow_html=True)
    
    # Login form
    with st.form("login_form"):
        username = st.text_input("Username", placeholder="Enter your username")
        password = st.text_input("Password", type="password", placeholder="Enter your password")
        submit_button = st.form_submit_button("Login", use_container_width=True)
        
        if submit_button:
            # Simple authentication (in production, use proper authentication)
            if username and password:
                st.session_state.authenticated = True
                st.session_state.username = username
                st.success("Login successful! Redirecting...")
                st.rerun()
            else:
                st.error("Please enter both username and password")
    
    st.markdown("""
            <div style='text-align: center; margin-top: 20px;'>
                <p style='color: #a0a0a0; font-size: 12px;'>
                    Demo Credentials: Any username and password
                </p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def logout():
    """
    Handle user logout
    """
    st.session_state.authenticated = False
    st.session_state.username = ''
    st.rerun()


def main():
    """
    Main application function
    """
    # Check authentication
    if not st.session_state.authenticated:
        login_page()
        return
    
    # Sidebar
    with st.sidebar:
        st.markdown("""
        <div style='text-align: center; padding: 20px 0;'>
            <h2 style='color: #00ff88; margin: 0;'>🌾 Smart Farm</h2>
            <p style='color: #a0a0a0; font-size: 12px; margin: 5px 0;'>AI-Powered Agriculture</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<hr>", unsafe_allow_html=True)
        
        # User info
        st.markdown(f"""
        <div style='padding: 10px; background-color: #1e1e2e; border-radius: 10px; margin: 10px 0;'>
            <p style='color: #a0a0a0; font-size: 12px; margin: 0;'>Logged in as:</p>
            <p style='color: #00ff88; font-size: 14px; font-weight: bold; margin: 5px 0 0 0;'>
                {st.session_state.username}
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<hr>", unsafe_allow_html=True)
        
        # Navigation
        st.markdown("### 📱 Navigation")
        
        page = st.radio(
            "",
            ["📊 Dashboard", "🌾 Crop Recommendation", "📈 Analytics", "📄 Reports", "ℹ️ About"],
            label_visibility="collapsed"
        )
        
        st.session_state.current_page = page
        
        st.markdown("<hr>", unsafe_allow_html=True)
        
        # Logout button
        if st.button("🚪 Logout", use_container_width=True):
            logout()
        
        # Footer
        st.markdown("""
        <div style='text-align: center; padding: 20px 0;'>
            <p style='color: #a0a0a0; font-size: 10px; margin: 0;'>
                © 2026 Final Year Project
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # Main content area
    page_mapping = {
        "📊 Dashboard": "pages/dashboard.py",
        "🌾 Crop Recommendation": "pages/crop_recommendation.py",
        "📈 Analytics": "pages/analytics.py",
        "📄 Reports": "pages/reports.py",
        "ℹ️ About": "pages/about.py"
    }
    
    selected_page = page_mapping.get(page)
    
    if selected_page:
        try:
            if page == "📊 Dashboard":
                from pages.dashboard import render_dashboard
                render_dashboard()
            elif page == "🌾 Crop Recommendation":
                from pages.crop_recommendation import render_crop_recommendation
                render_crop_recommendation()
            elif page == "📈 Analytics":
                from pages.analytics import render_analytics
                render_analytics()
            elif page == "📄 Reports":
                from pages.reports import render_reports
                render_reports()
            elif page == "ℹ️ About":
                from pages.about import render_about
                render_about()
        except ImportError as e:
            st.error(f"Error loading page: {e}")
            st.info("Please ensure all page files are in the 'pages' directory.")


if __name__ == "__main__":
    main()
