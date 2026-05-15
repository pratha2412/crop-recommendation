"""
Helper Functions
Utility functions for the application including sensor simulation, 
data generation, and common operations
"""

import random
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import streamlit as st



def get_crop_recommendation_info(crop_name):
    """
    Get detailed information about a recommended crop
    
    Args:
        crop_name (str): Name of the crop
        
    Returns:
        dict: Dictionary containing crop information
    """
    crop_info = {
        'rice': {
            'description': 'Rice is a staple food crop that requires high water and warm temperatures.',
            'water_requirement': 'High (1500-2500mm)',
            'growing_season': 'Kharif (Monsoon)',
            'soil_type': 'Clay loam with good water retention',
            'fertilizer': 'High N, moderate P, moderate K'
        },
        'wheat': {
            'description': 'Wheat is a winter crop that requires moderate water and cool temperatures.',
            'water_requirement': 'Moderate (450-650mm)',
            'growing_season': 'Rabi (Winter)',
            'soil_type': 'Well-drained loam soil',
            'fertilizer': 'High N, moderate P, moderate K'
        },
        'maize': {
            'description': 'Maize is a versatile crop suitable for various climatic conditions.',
            'water_requirement': 'Moderate (500-800mm)',
            'growing_season': 'Both Kharif and Rabi',
            'soil_type': 'Well-drained fertile soil',
            'fertilizer': 'High N, moderate P, high K'
        },
        'cotton': {
            'description': 'Cotton is a fiber crop that requires warm temperatures and moderate water.',
            'water_requirement': 'Moderate (700-1300mm)',
            'growing_season': 'Kharif',
            'soil_type': 'Black cotton soil or alluvial soil',
            'fertilizer': 'Moderate N, high P, high K'
        },
        'sugarcane': {
            'description': 'Sugarcane is a cash crop requiring high water and long growing period.',
            'water_requirement': 'Very High (1500-2500mm)',
            'growing_season': 'Year-round (12-18 months)',
            'soil_type': 'Deep loamy soil with good drainage',
            'fertilizer': 'High N, high P, high K'
        }
    }
    
    # Return crop info if available, otherwise return generic info
    return crop_info.get(crop_name.lower(), {
        'description': f'{crop_name} is a suitable crop for the given soil and climate conditions.',
        'water_requirement': 'Moderate to High',
        'growing_season': 'Depends on local climate',
        'soil_type': 'Well-drained fertile soil',
        'fertilizer': 'Balanced NPK fertilizer recommended'
    })



def format_confidence_score(score):
    """
    Format confidence score for display
    
    Args:
        score (float): Confidence score (0-1)
        
    Returns:
        str: Formatted confidence score as percentage
    """
    percentage = score * 100
    if percentage >= 90:
        return f"{percentage:.1f}% (Very High Confidence)"
    elif percentage >= 70:
        return f"{percentage:.1f}% (High Confidence)"
    elif percentage >= 50:
        return f"{percentage:.1f}% (Moderate Confidence)"
    else:
        return f"{percentage:.1f}% (Low Confidence)"


def create_status_card(title, value, status, color):
    """
    Create HTML for a status card
    
    Args:
        title (str): Card title
        value (str): Card value
        status (str): Status text
        color (str): Color for the status indicator
        
    Returns:
        str: HTML string for the card
    """
    html = f"""
    <div style="background-color: #1e1e1e; padding: 20px; border-radius: 10px; 
                border-left: 5px solid {color}; margin: 10px 0;">
        <h3 style="color: #ffffff; margin: 0 0 10px 0; font-size: 16px;">{title}</h3>
        <p style="color: #00ff88; margin: 0; font-size: 24px; font-weight: bold;">{value}</p>
        <p style="color: #888888; margin: 5px 0 0 0; font-size: 14px;">{status}</p>
    </div>
    """
    return html


def get_soil_health_indicator(n, p, k, ph):
    """
    Calculate overall soil health indicator based on NPK and pH values
    
    Args:
        n (float): Nitrogen value
        p (float): Phosphorus value
        k (float): Potassium value
        ph (float): pH value
        
    Returns:
        tuple: (health_score (float), health_status (str))
    """
    # Normalize values (simplified scoring)
    n_score = min(n / 140, 1) * 100
    p_score = min(p / 145, 1) * 100
    k_score = min(k / 205, 1) * 100
    
    # pH score (optimal range 6.0-7.5)
    if 6.0 <= ph <= 7.5:
        ph_score = 100
    elif 5.5 <= ph <= 8.0:
        ph_score = 80
    else:
        ph_score = 60
    
    # Overall score
    overall_score = (n_score + p_score + k_score + ph_score) / 4
    
    if overall_score >= 80:
        return overall_score, "Excellent"
    elif overall_score >= 60:
        return overall_score, "Good"
    elif overall_score >= 40:
        return overall_score, "Moderate"
    else:
        return overall_score, "Poor"


def export_to_csv(data, filename):
    """
    Export data to CSV format for download
    
    Args:
        data (pd.DataFrame): Data to export
        filename (str): Name of the file
        
    Returns:
        str: CSV string
    """
    return data.to_csv(index=False).encode('utf-8')
