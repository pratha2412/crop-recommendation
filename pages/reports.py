"""
Reports Page
System reports and data export for the ML Model
"""

import streamlit as st
import pandas as pd
from datetime import datetime
import os

def render_reports():
    """
    Render the ML reports page
    """
    st.set_page_config(
        page_title="Reports - ML Crop Recommendation",
        page_icon="📄",
        layout="wide"
    )
    
    try:
        with open('assets/style.css', 'r') as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
    except FileNotFoundError:
        pass
    
    st.markdown("""
    <div style='text-align: center; padding: 20px;'>
        <h1>📄 ML Reports & Data Export</h1>
        <p style='color: #a0a0a0;'>Download datasets and model summaries</p>
    </div>
    <hr>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 💾 Dataset Export")
        st.markdown("""
        <div class="info-box">
            <p>Download the full Kaggle Crop Recommendation dataset used to train the machine learning model.</p>
            <ul>
                <li><strong>Rows:</strong> 2200</li>
                <li><strong>Features:</strong> N, P, K, Temperature, Humidity, pH, Rainfall</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        try:
            df = pd.read_csv('Crop_recommendation.csv')
            csv_data = df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Download Crop Dataset (CSV)",
                data=csv_data,
                file_name=f'crop_dataset_{datetime.now().strftime("%Y%m%d")}.csv',
                mime='text/csv',
                use_container_width=True
            )
        except Exception:
            st.error("Dataset not found.")
            
    with col2:
        st.markdown("### 🤖 Model Insights Export")
        st.markdown("""
        <div class="success-box">
            <p>Download a summary of the Random Forest model's performance, including feature importance and accuracy metrics.</p>
        </div>
        """, unsafe_allow_html=True)
        
        try:
            import joblib
            model_data = joblib.load('models/crop_model.pkl')
            
            # Create a summary dataframe
            summary_data = {
                'Metric': ['Algorithm', 'Accuracy', 'Total Classes'],
                'Value': ['Random Forest', f"{model_data['accuracy']:.2%}", len(model_data['label_encoder'].classes_)]
            }
            summary_df = pd.DataFrame(summary_data)
            
            # Combine with feature importance
            fi_df = model_data['feature_importance'].copy()
            fi_df.columns = ['Metric', 'Value'] # Rename to match summary_df
            fi_df['Metric'] = fi_df['Metric'].apply(lambda x: f"Feature Importance: {x}")
            
            final_report = pd.concat([summary_df, fi_df], ignore_index=True)
            csv_report = final_report.to_csv(index=False).encode('utf-8')
            
            st.download_button(
                label="📥 Download Model Summary (CSV)",
                data=csv_report,
                file_name=f'model_summary_{datetime.now().strftime("%Y%m%d")}.csv',
                mime='text/csv',
                use_container_width=True
            )
        except Exception:
            st.error("Model file not found. Train the model first.")

if __name__ == "__main__":
    render_reports()
