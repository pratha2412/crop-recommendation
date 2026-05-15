"""
Crop Recommendation Page
ML-based crop recommendation system using trained Random Forest model
"""

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.helpers import get_crop_recommendation_info, format_confidence_score, get_soil_health_indicator


def render_crop_recommendation():
    """
    Render the crop recommendation page
    """
    st.set_page_config(
        page_title="Crop Recommendation - Smart Irrigation System",
        page_icon="🌾",
        layout="wide"
    )
    
    # Apply custom CSS
    with open('assets/style.css', 'r') as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
    
    # Page Header
    st.markdown("""
    <div style='text-align: center; padding: 20px;'>
        <h1>🌾 AI-Powered Crop Recommendation</h1>
        <p style='color: #a0a0a0;'>Get intelligent crop suggestions based on soil and climate conditions</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<hr>", unsafe_allow_html=True)
    
    # Load the trained model
    try:
        model_data = joblib.load('models/crop_model.pkl')
        model = model_data['model']
        label_encoder = model_data['label_encoder']
        feature_columns = model_data['feature_columns']
        model_accuracy = model_data['accuracy']
    except FileNotFoundError:
        st.error("Model not found! Please train the model first by running: python models/train_model.py")
        st.info("The model file should be located at: models/crop_model.pkl")
        return
    
    # Display model information
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Model Accuracy", f"{model_accuracy:.2%}")
    with col2:
        st.metric("Crop Classes", len(label_encoder.classes_))
    with col3:
        st.metric("Algorithm", "Random Forest")
    
    st.markdown("<hr>", unsafe_allow_html=True)
    
    # Input Form
    st.markdown("### 📝 Enter Soil and Climate Parameters")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Soil Nutrients")
        n = st.slider("Nitrogen (N) - kg/ha", 0, 140, 90, help="Nitrogen content in soil")
        p = st.slider("Phosphorus (P) - kg/ha", 0, 145, 42, help="Phosphorus content in soil")
        k = st.slider("Potassium (K) - kg/ha", 0, 205, 43, help="Potassium content in soil")
        ph = st.slider("pH Level", 0.0, 14.0, 6.5, 0.1, help="Soil pH value")
    
    with col2:
        st.markdown("#### Climate Conditions")
        temperature = st.slider("Temperature - °C", 0.0, 50.0, 25.0, 0.1, help="Average temperature")
        humidity = st.slider("Humidity - %", 0.0, 100.0, 70.0, 0.1, help="Relative humidity")
        rainfall = st.slider("Rainfall - mm", 0.0, 300.0, 100.0, 0.1, help="Annual rainfall")
    
    st.markdown("<hr>", unsafe_allow_html=True)
    
    # Predict Button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        predict_button = st.button("🔮 Predict Best Crop", use_container_width=True, type="primary")
    
    if predict_button:
        # Prepare input data
        input_data = np.array([[n, p, k, temperature, humidity, ph, rainfall]])
        
        # Make prediction
        prediction = model.predict(input_data)
        predicted_crop = label_encoder.inverse_transform(prediction)[0]
        
        # Get prediction probabilities
        prediction_proba = model.predict_proba(input_data)
        confidence = np.max(prediction_proba)
        
        # Get top 3 predictions
        top_3_indices = np.argsort(prediction_proba[0])[-3:][::-1]
        top_3_crops = label_encoder.inverse_transform(top_3_indices)
        top_3_probs = prediction_proba[0][top_3_indices]
        
        # Display results
        st.markdown("<hr>", unsafe_allow_html=True)
        st.markdown("### 🎯 Prediction Results")
        
        # Main prediction
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown(f"""
            <div class="prediction-result">
                <h3 style="color: #a0a0a0; margin: 0;">Recommended Crop</h3>
                <h2>{predicted_crop.upper()}</h2>
                <p style="color: #00ff88; font-size: 18px; margin: 10px 0;">{format_confidence_score(confidence)}</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Soil health indicator
        health_score, health_status = get_soil_health_indicator(n, p, k, ph)
        st.markdown(f"""
        <div class="info-box">
            <h3>🧪 Soil Health Assessment</h3>
            <p><strong>Overall Score:</strong> {health_score:.1f}/100 ({health_status})</p>
            <p><strong>Nitrogen:</strong> {n} kg/ha | <strong>Phosphorus:</strong> {p} kg/ha | <strong>Potassium:</strong> {k} kg/ha</p>
            <p><strong>pH Level:</strong> {ph} ({'Optimal' if 6.0 <= ph <= 7.5 else 'Needs Adjustment'})</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Crop information
        crop_info = get_crop_recommendation_info(predicted_crop)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"""
            <div class="success-box">
                <h3>📋 Crop Information</h3>
                <p><strong>Description:</strong> {crop_info['description']}</p>
                <p><strong>Water Requirement:</strong> {crop_info['water_requirement']}</p>
                <p><strong>Growing Season:</strong> {crop_info['growing_season']}</p>
                <p><strong>Soil Type:</strong> {crop_info['soil_type']}</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="info-box">
                <h3>💊 Fertilizer Recommendation</h3>
                <p><strong>NPK Ratio:</strong> {crop_info['fertilizer']}</p>
                <p><strong>Application:</strong> Apply fertilizer in split doses during growing season</p>
                <p><strong>Timing:</strong> Base application at planting, top dressing during growth stages</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Top 3 alternatives
        st.markdown("### 🏆 Top 3 Crop Recommendations")
        
        top_3_df = pd.DataFrame({
            'Rank': [1, 2, 3],
            'Crop': top_3_crops,
            'Confidence': [f"{prob*100:.2f}%" for prob in top_3_probs]
        })
        
        st.dataframe(top_3_df, use_container_width=True, hide_index=True)
        
        # Input summary
        st.markdown("### 📊 Input Parameters Summary")
        
        input_summary = pd.DataFrame({
            'Parameter': ['Nitrogen (N)', 'Phosphorus (P)', 'Potassium (K)', 'Temperature', 
                          'Humidity', 'pH Level', 'Rainfall'],
            'Value': [f"{n} kg/ha", f"{p} kg/ha", f"{k} kg/ha", f"{temperature}°C", 
                     f"{humidity}%", f"{ph}", f"{rainfall}mm"],
            'Status': ['High' if n > 100 else 'Moderate' if n > 50 else 'Low',
                      'High' if p > 100 else 'Moderate' if p > 50 else 'Low',
                      'High' if k > 150 else 'Moderate' if k > 80 else 'Low',
                      'High' if temperature > 30 else 'Moderate' if temperature > 20 else 'Low',
                      'High' if humidity > 80 else 'Moderate' if humidity > 50 else 'Low',
                      'Optimal' if 6.0 <= ph <= 7.5 else 'Needs Adjustment',
                      'High' if rainfall > 200 else 'Moderate' if rainfall > 100 else 'Low']
        })
        
        st.dataframe(input_summary, use_container_width=True, hide_index=True)
        
        # Farming recommendations
        st.markdown("### 🌱 Farming Recommendations")
        
        recommendations = []
        
        # Temperature-based recommendations
        if temperature < 15:
            recommendations.append("⚠️ Temperature is low. Consider cold-resistant crops or use greenhouse cultivation.")
        elif temperature > 35:
            recommendations.append("⚠️ Temperature is high. Ensure adequate irrigation and consider heat-tolerant varieties.")
        else:
            recommendations.append("✅ Temperature is optimal for most crops.")
        
        # Humidity-based recommendations
        if humidity < 40:
            recommendations.append("⚠️ Low humidity may increase water requirements. Monitor soil moisture closely.")
        elif humidity > 90:
            recommendations.append("⚠️ High humidity may promote fungal diseases. Ensure proper ventilation and drainage.")
        else:
            recommendations.append("✅ Humidity levels are suitable for healthy crop growth.")
        
        # Rainfall-based recommendations
        if rainfall < 50:
            recommendations.append("⚠️ Low rainfall area. Implement efficient irrigation systems and drought-resistant crops.")
        elif rainfall > 250:
            recommendations.append("⚠️ High rainfall area. Ensure proper drainage to prevent waterlogging.")
        else:
            recommendations.append("✅ Rainfall is adequate for crop cultivation.")
        
        # pH-based recommendations
        if ph < 5.5:
            recommendations.append("⚠️ Soil is acidic. Apply lime to raise pH levels.")
        elif ph > 8.0:
            recommendations.append("⚠️ Soil is alkaline. Apply sulfur or organic matter to lower pH.")
        else:
            recommendations.append("✅ pH level is optimal for nutrient availability.")
        
        # Display recommendations
        for rec in recommendations:
            if "⚠️" in rec:
                st.markdown(f"""
                <div class="warning-box">
                    <p>{rec}</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="success-box">
                    <p>{rec}</p>
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown("<hr>", unsafe_allow_html=True)
    
    # Information about the model
    with st.expander("ℹ️ About the Recommendation Model"):
        st.markdown("""
        ### Model Details
        
        - **Algorithm**: Random Forest Classifier
        - **Training Data**: Kaggle Crop Recommendation Dataset
        - **Features Used**: N, P, K, Temperature, Humidity, pH, Rainfall
        - **Number of Crops**: 22 different crop types
        - **Model Accuracy**: {:.2f}%
        
        ### How It Works
        
        The model analyzes soil nutrient levels (N, P, K), soil pH, and climatic conditions 
        (temperature, humidity, rainfall) to recommend the most suitable crop for cultivation. 
        The Random Forest algorithm uses multiple decision trees to make accurate predictions 
        based on historical agricultural data.
        
        ### Feature Importance
        
        The model considers all input features, with rainfall and temperature typically being 
        the most influential factors in crop selection.
        """.format(model_accuracy * 100))
    
    # Footer
    st.markdown("""
    <div class="footer">
        <p>AI-Based Smart Irrigation and Crop Recommendation System</p>
        <p>© 2026 Final Year Engineering Project</p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    render_crop_recommendation()
