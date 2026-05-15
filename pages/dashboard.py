"""
Dashboard Page
Provides an overview of the Machine Learning model and dataset statistics
"""

import streamlit as st
import pandas as pd
import joblib
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def render_dashboard():
    """
    Render the main ML dashboard page
    """
    st.set_page_config(
        page_title="Dashboard - ML Crop Recommendation",
        page_icon="📊",
        layout="wide"
    )
    
    # Apply custom CSS
    try:
        with open('assets/style.css', 'r') as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
    except FileNotFoundError:
        pass
    
    st.markdown("""
    <div style='text-align: center; padding: 20px;'>
        <h1>🌾 Machine Learning Dashboard</h1>
        <p style='color: #a0a0a0;'>Overview of Model Performance and Dataset</p>
    </div>
    <hr>
    """, unsafe_allow_html=True)
    
    # Try loading model and data
    try:
        model_data = joblib.load('models/crop_model.pkl')
        df = pd.read_csv('Crop_recommendation.csv')
    except Exception as e:
        st.error("Could not load model or dataset. Please ensure they exist.")
        return

    accuracy = model_data['accuracy']
    n_classes = len(model_data['label_encoder'].classes_)
    
    # Key Metrics Row
    st.markdown("### 🚀 Model Highlights")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card success">
            <h3 style="margin: 0; color: #a0a0a0; font-size: 14px;">🎯 Model Accuracy</h3>
            <p style="margin: 10px 0; font-size: 32px; font-weight: bold; color: #00ff88;">{accuracy:.2%}</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <h3 style="margin: 0; color: #a0a0a0; font-size: 14px;">🌾 Crop Classes</h3>
            <p style="margin: 10px 0; font-size: 32px; font-weight: bold; color: #00a8ff;">{n_classes}</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <h3 style="margin: 0; color: #a0a0a0; font-size: 14px;">📊 Dataset Records</h3>
            <p style="margin: 10px 0; font-size: 32px; font-weight: bold; color: #feca57;">{len(df):,}</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <h3 style="margin: 0; color: #a0a0a0; font-size: 14px;">🧠 Algorithm</h3>
            <p style="margin: 10px 0; font-size: 32px; font-weight: bold; color: #ff6b6b;">Random Forest</p>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown("<hr>", unsafe_allow_html=True)
    
    # Feature Importance & Data Preview
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("### ⭐ Top Influential Features")
        importance_df = model_data['feature_importance'].head(4)
        
        for _, row in importance_df.iterrows():
            st.markdown(f"""
            <div style="background-color: #1e1e1e; padding: 15px; border-radius: 8px; margin-bottom: 10px;">
                <div style="display: flex; justify-content: space-between;">
                    <strong style="color: #ffffff;">{row['Feature'].title()}</strong>
                    <span style="color: #00ff88;">{row['Importance']:.1%}</span>
                </div>
                <div style="width: 100%; background-color: #333; height: 8px; border-radius: 4px; margin-top: 8px;">
                    <div style="width: {row['Importance']*100}%; background-color: #00ff88; height: 100%; border-radius: 4px;"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
    with col2:
        st.markdown("### 📋 Dataset Snapshot")
        st.dataframe(df.head(6), use_container_width=True)
        
        st.info("Head over to the **Analytics** page for deep-dive visualizations of this data, or the **Crop Recommendation** page to test the model!")

if __name__ == "__main__":
    render_dashboard()
