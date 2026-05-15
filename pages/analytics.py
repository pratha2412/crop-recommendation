"""
Analytics Page
Data visualization and analytics for agricultural insights
"""

import streamlit as st
import pandas as pd
import numpy as np
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.visualization import (
    create_correlation_heatmap,
    create_crop_distribution_chart,
    create_rainfall_analysis_chart,
    create_accuracy_chart
)


def render_analytics():
    """
    Render the analytics page
    """
    st.set_page_config(
        page_title="Analytics - Smart Irrigation System",
        page_icon="📊",
        layout="wide"
    )
    
    # Apply custom CSS
    with open('assets/style.css', 'r') as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
    
    # Page Header
    st.markdown("""
    <div style='text-align: center; padding: 20px;'>
        <h1>📊 Agricultural Analytics</h1>
        <p style='color: #a0a0a0;'>Comprehensive data analysis and visualization</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<hr>", unsafe_allow_html=True)
    
    # Load dataset
    try:
        df = pd.read_csv('Crop_recommendation.csv')
        st.success("Dataset loaded successfully!")
    except FileNotFoundError:
        st.error("Dataset not found! Please ensure Crop_recommendation.csv is in the project directory.")
        return
    
    # Dataset Overview
    st.markdown("### 📋 Dataset Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Records", f"{len(df):,}")
    
    with col2:
        st.metric("Features", df.shape[1] - 1)
    
    with col3:
        st.metric("Crop Types", df['label'].nunique())
    
    with col4:
        st.metric("Data Columns", df.shape[1])
    
    # Display sample data
    with st.expander("👁️ View Sample Data"):
        st.dataframe(df.head(10), use_container_width=True)
    
    st.markdown("<hr>", unsafe_allow_html=True)
    
    # Analytics Tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "📈 Feature Analysis", 
        "🌾 Crop Distribution", 
        "🌡️ Climate Analysis", 
        "🧪 Soil Analysis"
    ])
    
    with tab1:
        st.markdown("### 🔍 Feature Correlation Analysis")
        
        # Correlation heatmap
        corr_chart = create_correlation_heatmap(df)
        st.plotly_chart(corr_chart, use_container_width=True)
        
        st.markdown("#### Feature Statistics")
        st.dataframe(df.describe(), use_container_width=True)
        
        # Feature distributions
        st.markdown("#### Feature Distributions")
        feature_cols = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
        selected_feature = st.selectbox("Select Feature to Visualize", feature_cols)
        
        if selected_feature:
            import plotly.express as px
            fig = px.histogram(
                df, 
                x=selected_feature, 
                nbins=30,
                title=f"Distribution of {selected_feature}",
                color_discrete_sequence=['#00ff88']
            )
            fig.update_layout(template='plotly_dark')
            st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        st.markdown("### 🌾 Crop Distribution Analysis")
        
        # Crop distribution pie chart
        crop_dist_chart = create_crop_distribution_chart(df)
        st.plotly_chart(crop_dist_chart, use_container_width=True)
        
        # Crop count by category
        st.markdown("#### Crop Count by Type")
        crop_counts = df['label'].value_counts().reset_index()
        crop_counts.columns = ['Crop', 'Count']
        
        import plotly.express as px
        bar_chart = px.bar(
            crop_counts,
            x='Crop',
            y='Count',
            title='Crop Frequency in Dataset',
            color='Count',
            color_continuous_scale='Viridis'
        )
        bar_chart.update_layout(template='plotly_dark', xaxis_tickangle=-45)
        st.plotly_chart(bar_chart, use_container_width=True)
        
        # Crop statistics
        st.markdown("#### Crop-wise Statistics")
        crop_stats = df.groupby('label').agg({
            'N': 'mean',
            'P': 'mean',
            'K': 'mean',
            'temperature': 'mean',
            'humidity': 'mean',
            'ph': 'mean',
            'rainfall': 'mean'
        }).round(2)
        
        st.dataframe(crop_stats, use_container_width=True)
    
    with tab3:
        st.markdown("### 🌡️ Climate Analysis")
        
        # Temperature vs Humidity scatter
        temp_humid_chart = px.scatter(
            df,
            x='temperature',
            y='humidity',
            color='label',
            title='Temperature vs Humidity by Crop',
            hover_data=['N', 'P', 'K'],
            opacity=0.7
        )
        temp_humid_chart.update_layout(template='plotly_dark')
        st.plotly_chart(temp_humid_chart, use_container_width=True)
        
        # Rainfall analysis
        st.markdown("#### Rainfall Distribution")
        rainfall_chart = px.histogram(
            df,
            x='rainfall',
            nbins=30,
            title='Rainfall Distribution',
            color_discrete_sequence=['#00a8ff']
        )
        rainfall_chart.update_layout(template='plotly_dark')
        st.plotly_chart(rainfall_chart, use_container_width=True)
        
        # Temperature distribution
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### Temperature Distribution")
            temp_chart = px.box(
                df,
                y='temperature',
                title='Temperature Range',
                color_discrete_sequence=['#ff6b6b']
            )
            temp_chart.update_layout(template='plotly_dark')
            st.plotly_chart(temp_chart, use_container_width=True)
        
        with col2:
            st.markdown("#### Humidity Distribution")
            humid_chart = px.box(
                df,
                y='humidity',
                title='Humidity Range',
                color_discrete_sequence=['#00a8ff']
            )
            humid_chart.update_layout(template='plotly_dark')
            st.plotly_chart(humid_chart, use_container_width=True)
        
        # Climate summary statistics
        st.markdown("#### Climate Summary")
        climate_stats = pd.DataFrame({
            'Metric': ['Average Temperature', 'Max Temperature', 'Min Temperature',
                      'Average Humidity', 'Max Humidity', 'Min Humidity'],
            'Value': [
                f"{df['temperature'].mean():.2f}°C",
                f"{df['temperature'].max():.2f}°C",
                f"{df['temperature'].min():.2f}°C",
                f"{df['humidity'].mean():.2f}%",
                f"{df['humidity'].max():.2f}%",
                f"{df['humidity'].min():.2f}%"
            ]
        })
        st.dataframe(climate_stats, use_container_width=True, hide_index=True)
    
    with tab4:
        st.markdown("### 🧪 Soil Analysis")
        
        # NPK Analysis
        st.markdown("#### Soil Nutrient Levels (NPK)")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Avg Nitrogen (N)", f"{df['N'].mean():.2f} kg/ha")
            st.metric("Max Nitrogen", f"{df['N'].max():.0f} kg/ha")
        
        with col2:
            st.metric("Avg Phosphorus (P)", f"{df['P'].mean():.2f} kg/ha")
            st.metric("Max Phosphorus", f"{df['P'].max():.0f} kg/ha")
        
        with col3:
            st.metric("Avg Potassium (K)", f"{df['K'].mean():.2f} kg/ha")
            st.metric("Max Potassium", f"{df['K'].max():.0f} kg/ha")
        
        # NPK Distribution
        import plotly.graph_objects as go
        from plotly.subplots import make_subplots
        
        fig = make_subplots(
            rows=1, cols=3,
            subplot_titles=('Nitrogen (N)', 'Phosphorus (P)', 'Potassium (K)')
        )
        
        fig.add_trace(go.Histogram(x=df['N'], name='N', marker_color='#00ff88'), row=1, col=1)
        fig.add_trace(go.Histogram(x=df['P'], name='P', marker_color='#00a8ff'), row=1, col=2)
        fig.add_trace(go.Histogram(x=df['K'], name='K', marker_color='#ff6b6b'), row=1, col=3)
        
        fig.update_layout(
            template='plotly_dark',
            height=400,
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # pH Analysis
        st.markdown("#### Soil pH Analysis")
        
        ph_chart = px.histogram(
            df,
            x='ph',
            nbins=30,
            title='pH Level Distribution',
            color_discrete_sequence=['#feca57']
        )
        
        # Add pH zones
        ph_chart.add_vline(x=5.5, line_dash="dash", line_color="red", 
                          annotation_text="Acidic Threshold")
        ph_chart.add_vline(x=7.5, line_dash="dash", line_color="red", 
                          annotation_text="Alkaline Threshold")
        
        ph_chart.update_layout(template='plotly_dark')
        st.plotly_chart(ph_chart, use_container_width=True)
        
        # pH classification
        def classify_ph(ph_value):
            if ph_value < 5.5:
                return "Acidic"
            elif ph_value <= 7.5:
                return "Optimal"
            else:
                return "Alkaline"
        
        df['ph_class'] = df['ph'].apply(classify_ph)
        ph_class_counts = df['ph_class'].value_counts()
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Acidic Soils", ph_class_counts.get('Acidic', 0))
        
        with col2:
            st.metric("Optimal Soils", ph_class_counts.get('Optimal', 0))
        
        with col3:
            st.metric("Alkaline Soils", ph_class_counts.get('Alkaline', 0))
        
        # Soil health score
        st.markdown("#### Soil Health Assessment")
        
        def calculate_soil_health(row):
            # Simplified soil health score
            n_score = min(row['N'] / 140, 1) * 25
            p_score = min(row['P'] / 145, 1) * 25
            k_score = min(row['K'] / 205, 1) * 25
            ph_score = 25 if 6.0 <= row['ph'] <= 7.5 else 15 if 5.5 <= row['ph'] <= 8.0 else 5
            return n_score + p_score + k_score + ph_score
        
        df['soil_health'] = df.apply(calculate_soil_health, axis=1)
        
        health_chart = px.histogram(
            df,
            x='soil_health',
            nbins=20,
            title='Soil Health Score Distribution',
            color_discrete_sequence=['#00ff88']
        )
        health_chart.update_layout(template='plotly_dark')
        st.plotly_chart(health_chart, use_container_width=True)
    
    st.markdown("<hr>", unsafe_allow_html=True)
    
    # Model Performance Analytics
    st.markdown("### 🤖 Model Performance Analytics")
    
    try:
        import joblib
        model_data = joblib.load('models/crop_model.pkl')
        model_accuracy = model_data['accuracy']
        feature_importance = model_data['feature_importance']
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Model Accuracy", f"{model_accuracy:.2%}")
        
        with col2:
            st.metric("Algorithm", "Random Forest")
        
        # Feature importance chart
        st.markdown("#### Feature Importance")
        import plotly.express as px
        
        fi_chart = px.bar(
            feature_importance,
            x='Importance',
            y='Feature',
            orientation='h',
            title='Feature Importance in Crop Prediction',
            color='Importance',
            color_continuous_scale='Viridis'
        )
        fi_chart.update_layout(template='plotly_dark')
        st.plotly_chart(fi_chart, use_container_width=True)
        
    except FileNotFoundError:
        st.warning("Model not found. Train the model to see performance analytics.")
    
    # Footer
    st.markdown("""
    <div class="footer">
        <p>AI-Based Smart Irrigation and Crop Recommendation System</p>
        <p>© 2026 Final Year Engineering Project</p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    render_analytics()
