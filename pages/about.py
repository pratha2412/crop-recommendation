"""
About Page
Project information, objectives, methodology, and architecture
"""

import streamlit as st
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def render_about():
    """
    Render the about page
    """
    st.set_page_config(
        page_title="About - Smart Irrigation System",
        page_icon="ℹ️",
        layout="wide"
    )
    
    # Apply custom CSS
    with open('assets/style.css', 'r') as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
    
    # Page Header
    st.markdown("""
    <div style='text-align: center; padding: 20px;'>
        <h1>ℹ️ About This Project</h1>
        <p style='color: #a0a0a0;'>AI-Based Smart Irrigation and Crop Recommendation System</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<hr>", unsafe_allow_html=True)
    
    # Project Overview
    st.markdown("### 📋 Project Overview")
    
    st.markdown("""
    <div class="info-box">
        <h3>Project Title</h3>
        <p><strong>AI-Based Crop Recommendation System</strong></p>
        <p>A comprehensive intelligent agriculture software platform that uses machine learning 
        and data analytics to optimize farming practices and improve crop yields.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Abstract
    st.markdown("### 📝 Abstract")
    
    st.markdown("""
    This project presents an intelligent agricultural system that leverages Artificial Intelligence 
    and Machine Learning to provide smart crop recommendations. By analyzing soil parameters, climate 
    conditions, and historical data, the system recommends the most suitable crops for cultivation.
    
    The platform features a user-friendly web interface built with Streamlit, providing 
    crop prediction tools and comprehensive analytics capabilities. The machine learning model, 
    trained on a comprehensive crop recommendation dataset, achieves high accuracy in predicting 
    optimal crops based on environmental and soil parameters.
    """)
    
    # Objectives
    st.markdown("### 🎯 Project Objectives")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="success-box">
            <h3>Primary Objectives</h3>
            <ul>
                <li>Develop an ML-based crop recommendation system</li>
                <li>Provide data analytics and visualization of agricultural data</li>
                <li>Optimize crop selection based on soil/climate profiles</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="info-box">
            <h3>Secondary Objectives</h3>
            <ul>
                <li>Improve crop yield predictions</li>
                <li>Enable data-driven farming decisions</li>
                <li>Demonstrate AI applications in agriculture</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Methodology
    st.markdown("### 🔬 Methodology")
    
    st.markdown("""
    <div class="info-box">
        <h3>Development Approach</h3>
        <p>The project follows a systematic software development lifecycle:</p>
        <ol>
            <li><strong>Data Collection:</strong> Kaggle Crop Recommendation Dataset with 2200+ records</li>
            <li><strong>Data Preprocessing:</strong> Cleaning, encoding, and feature engineering</li>
            <li><strong>Model Training:</strong> Random Forest Classifier with hyperparameter tuning</li>
            <li><strong>Model Evaluation:</strong> Accuracy, confusion matrix, and classification report</li>
            <li><strong>Web Application:</strong> Streamlit-based interactive interface</li>
            <li><strong>Integration:</strong> Seamless interaction with the ML model</li>
            <li><strong>Testing:</strong> Comprehensive testing of prediction features</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)
    
    # Technologies Used
    st.markdown("### 💻 Technologies Used")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3 style="margin: 0; color: #a0a0a0; font-size: 14px;">Programming Language</h3>
            <p style="margin: 10px 0; font-size: 24px; font-weight: bold; color: #00ff88;">Python 3.8+</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="metric-card">
            <h3 style="margin: 0; color: #a0a0a0; font-size: 14px;">Web Framework</h3>
            <p style="margin: 10px 0; font-size: 24px; font-weight: bold; color: #00a8ff;">Streamlit</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3 style="margin: 0; color: #a0a0a0; font-size: 14px;">ML Library</h3>
            <p style="margin: 10px 0; font-size: 24px; font-weight: bold; color: #ff6b6b;">Scikit-learn</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="metric-card">
            <h3 style="margin: 0; color: #a0a0a0; font-size: 14px;">Data Processing</h3>
            <p style="margin: 10px 0; font-size: 24px; font-weight: bold; color: #feca57;">Pandas & NumPy</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3 style="margin: 0; color: #a0a0a0; font-size: 14px;">Visualization</h3>
            <p style="margin: 10px 0; font-size: 24px; font-weight: bold; color: #00ff88;">Plotly</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="metric-card">
            <h3 style="margin: 0; color: #a0a0a0; font-size: 14px;">Model Persistence</h3>
            <p style="margin: 10px 0; font-size: 24px; font-weight: bold; color: #00a8ff;">Joblib</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Architecture
    st.markdown("### 🏗️ System Architecture")
    
    st.markdown("""
    <div class="info-box">
        <h3>Architecture Overview</h3>
        <p>The system follows a modular, layered architecture:</p>
        
        <h4>1. Data Layer</h4>
        <ul>
            <li>Crop Recommendation Dataset (CSV)</li>
        </ul>
        
        <h4>2. Processing Layer</h4>
        <ul>
            <li>Data Preprocessing Module</li>
            <li>Feature Engineering</li>
            <li>Data Validation</li>
        </ul>
        
        <h4>3. ML Layer</h4>
        <ul>
            <li>Random Forest Classifier Model</li>
            <li>Model Training Pipeline</li>
            <li>Prediction Engine</li>
        </ul>
        
        <h4>4. Application Layer</h4>
        <ul>
            <li>Streamlit Web Interface</li>
            <li>Crop Recommendation Module</li>
            <li>Analytics Module</li>
        </ul>
        
        <h4>5. Visualization Layer</h4>
        <ul>
            <li>Interactive Charts (Plotly)</li>
            <li>Heatmaps</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Features
    st.markdown("### ✨ Key Features")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="success-box">
            <h3>🌾 Crop Recommendation</h3>
            <p>AI-powered crop suggestions based on soil nutrients (N, P, K), 
            pH levels, temperature, humidity, and rainfall data.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="info-box">
            <h3>📈 Advanced Analytics</h3>
            <p>Comprehensive data analysis with correlation heatmaps, 
            distribution charts, and trend visualizations.</p>
        </div>
        
        <div class="info-box">
            <h3>🎨 Professional UI</h3>
            <p>Modern, responsive interface with dark theme, custom styling, 
            and intuitive navigation.</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Future Scope
    st.markdown("### 🚀 Future Scope")
    
    st.markdown("""
    <div class="warning-box">
        <h3>Potential Enhancements</h3>
        <ul>
            <li><strong>IoT Integration:</strong> Connect with real soil moisture sensors and weather stations</li>
            <li><strong>Mobile App:</strong> Develop a companion mobile application for remote monitoring</li>
            <li><strong>Advanced ML Models:</strong> Implement deep learning models for improved accuracy</li>
            <li><strong>Multi-crop Planning:</strong> Support for crop rotation and seasonal planning</li>
            <li><strong>Disease Detection:</strong> Add plant disease detection using image recognition</li>
            <li><strong>Weather Forecasting:</strong> Integrate weather API for predictive irrigation</li>
            <li><strong>Yield Prediction:</strong> Add crop yield estimation based on historical data</li>
            <li><strong>Market Integration:</strong> Connect with agricultural market prices for economic analysis</li>
            <li><strong>Multi-language Support:</strong> Add support for regional languages</li>
            <li><strong>Cloud Deployment:</strong> Deploy on cloud platforms for scalability</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Project Team
    st.markdown("### 👥 Project Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3 style="margin: 0; color: #a0a0a0; font-size: 14px;">Project Type</h3>
            <p style="margin: 10px 0; font-size: 20px; font-weight: bold; color: #00ff88;">Final Year Engineering Project</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="metric-card">
            <h3 style="margin: 0; color: #a0a0a0; font-size: 14px;">Academic Year</h3>
            <p style="margin: 10px 0; font-size: 20px; font-weight: bold; color: #00a8ff;">2025-2026</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3 style="margin: 0; color: #a0a0a0; font-size: 14px;">Domain</h3>
            <p style="margin: 10px 0; font-size: 20px; font-weight: bold; color: #ff6b6b;">Agricultural Technology</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="metric-card">
            <h3 style="margin: 0; color: #a0a0a0; font-size: 14px;">Technologies</h3>
            <p style="margin: 10px 0; font-size: 20px; font-weight: bold; color: #feca57;">AI, ML, IoT</p>
        </div>
        """, unsafe_allow_html=True)
    
    # References
    st.markdown("### 📚 References")
    
    st.markdown("""
    <div class="info-box">
        <h3>Data Source</h3>
        <p><strong>Kaggle Crop Recommendation Dataset</strong></p>
        <p>Comprehensive agricultural dataset containing soil parameters, climate conditions, 
        and crop labels for machine learning applications in agriculture.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Footer
    st.markdown("""
    <div class="footer">
        <p>AI-Based Smart Irrigation and Crop Recommendation System</p>
        <p>© 2026 Final Year Engineering Project</p>
        <p>Demonstrating the application of Artificial Intelligence and Machine Learning in Smart Agriculture</p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    render_about()
