"""
Visualization Utilities
Handles creation of charts and graphs for data analysis and model insights
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots


def create_feature_importance_chart(feature_importance_df):
    """
    Create a horizontal bar chart showing feature importance
    
    Args:
        feature_importance_df (pd.DataFrame): DataFrame with Feature and Importance columns
        
    Returns:
        plotly.graph_objects.Figure: Feature importance bar chart
    """
    fig = go.Figure(data=[
        go.Bar(
            x=feature_importance_df['Importance'],
            y=feature_importance_df['Feature'],
            orientation='h',
            marker=dict(
                color=feature_importance_df['Importance'],
                colorscale='Viridis',
                showscale=True
            ),
            text=feature_importance_df['Importance'].round(3),
            textposition='outside'
        )
    ])
    
    fig.update_layout(
        title='Feature Importance',
        xaxis_title='Importance Score',
        yaxis_title='Features',
        height=500,
        margin=dict(l=20, r=20, t=60, b=20),
        template='plotly_dark'
    )
    
    return fig


def create_confusion_matrix_heatmap(cm, class_names):
    """
    Create a heatmap for confusion matrix
    
    Args:
        cm (np.array): Confusion matrix
        class_names (list): List of class names
        
    Returns:
        plotly.graph_objects.Figure: Confusion matrix heatmap
    """
    fig = go.Figure(data=go.Heatmap(
        z=cm,
        x=class_names,
        y=class_names,
        colorscale='Blues',
        showscale=True,
        text=cm,
        texttemplate='%{text}',
        textfont={"size": 10}
    ))
    
    fig.update_layout(
        title='Confusion Matrix',
        xaxis_title='Predicted',
        yaxis_title='Actual',
        height=600,
        width=600,
        template='plotly_dark'
    )
    
    return fig


def create_correlation_heatmap(df):
    """
    Create a correlation heatmap for the dataset
    
    Args:
        df (pd.DataFrame): Input dataset
        
    Returns:
        plotly.graph_objects.Figure: Correlation heatmap
    """
    # Select only numeric columns
    numeric_df = df.select_dtypes(include=[np.number])
    corr_matrix = numeric_df.corr()
    
    fig = go.Figure(data=go.Heatmap(
        z=corr_matrix.values,
        x=corr_matrix.columns,
        y=corr_matrix.columns,
        colorscale='RdBu',
        zmid=0,
        showscale=True,
        text=corr_matrix.values.round(2),
        texttemplate='%{text}',
        textfont={"size": 9}
    ))
    
    fig.update_layout(
        title='Feature Correlation Matrix',
        height=600,
        width=700,
        template='plotly_dark'
    )
    
    return fig


def create_crop_distribution_chart(df):
    """
    Create a pie chart showing crop distribution in dataset
    
    Args:
        df (pd.DataFrame): Input dataset with 'label' column
        
    Returns:
        plotly.graph_objects.Figure: Crop distribution pie chart
    """
    crop_counts = df['label'].value_counts()
    
    fig = go.Figure(data=[go.Pie(
        labels=crop_counts.index,
        values=crop_counts.values,
        hole=0.3,
        textinfo='label+percent',
        textposition='outside'
    )])
    
    fig.update_layout(
        title='Crop Distribution in Dataset',
        height=500,
        template='plotly_dark'
    )
    
    return fig




def create_rainfall_analysis_chart(df):
    """
    Create a scatter plot showing rainfall vs crop distribution
    
    Args:
        df (pd.DataFrame): Input dataset
        
    Returns:
        plotly.graph_objects.Figure: Rainfall analysis scatter plot
    """
    fig = px.scatter(
        df,
        x='rainfall',
        y='temperature',
        color='label',
        size='humidity',
        hover_data=['N', 'P', 'K'],
        title='Rainfall vs Temperature by Crop'
    )
    
    fig.update_layout(
        height=500,
        template='plotly_dark'
    )
    
    return fig


def create_accuracy_chart(accuracy_scores):
    """
    Create a line chart showing model accuracy over iterations
    
    Args:
        accuracy_scores (list): List of accuracy scores
        
    Returns:
        plotly.graph_objects.Figure: Accuracy trend chart
    """
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        y=accuracy_scores,
        mode='lines+markers',
        name='Accuracy',
        line=dict(color='#00ff88', width=3),
        marker=dict(size=8)
    ))
    
    fig.update_layout(
        title='Model Accuracy Over Training Iterations',
        xaxis_title='Iteration',
        yaxis_title='Accuracy',
        height=400,
        template='plotly_dark'
    )
    
    return fig
