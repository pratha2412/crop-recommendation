"""
Data Preprocessing Utilities
Handles data loading, cleaning, and transformation for the crop recommendation system
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split


def load_dataset(filepath):
    """
    Load the crop recommendation dataset from CSV file
    
    Args:
        filepath (str): Path to the CSV file
        
    Returns:
        pd.DataFrame: Loaded dataset
    """
    try:
        df = pd.read_csv(filepath)
        print(f"Dataset loaded successfully with {df.shape[0]} rows and {df.shape[1]} columns")
        return df
    except FileNotFoundError:
        print(f"Error: File not found at {filepath}")
        return None
    except Exception as e:
        print(f"Error loading dataset: {e}")
        return None


def clean_data(df):
    """
    Clean the dataset by handling missing values and outliers
    
    Args:
        df (pd.DataFrame): Input dataset
        
    Returns:
        pd.DataFrame: Cleaned dataset
    """
    # Check for missing values
    if df.isnull().sum().sum() > 0:
        print("Missing values found:")
        print(df.isnull().sum())
        # Fill missing values with median for numeric columns
        numeric_columns = df.select_dtypes(include=[np.number]).columns
        for col in numeric_columns:
            df[col].fillna(df[col].median(), inplace=True)
    
    # Remove duplicates
    initial_rows = len(df)
    df.drop_duplicates(inplace=True)
    if len(df) < initial_rows:
        print(f"Removed {initial_rows - len(df)} duplicate rows")
    
    return df


def encode_labels(df, label_column='label'):
    """
    Encode categorical labels to numeric values
    
    Args:
        df (pd.DataFrame): Input dataset
        label_column (str): Name of the label column
        
    Returns:
        tuple: (df with encoded labels, label encoder object)
    """
    le = LabelEncoder()
    df[label_column + '_encoded'] = le.fit_transform(df[label_column])
    print(f"Encoded {len(le.classes_)} unique crop classes")
    print(f"Crop classes: {le.classes_}")
    return df, le


def prepare_features(df, feature_columns, label_column='label'):
    """
    Prepare feature matrix and target vector for model training
    
    Args:
        df (pd.DataFrame): Input dataset
        feature_columns (list): List of feature column names
        label_column (str): Name of the label column
        
    Returns:
        tuple: (X, y) where X is feature matrix and y is target vector
    """
    X = df[feature_columns].values
    y = df[label_column + '_encoded'].values if label_column + '_encoded' in df.columns else df[label_column].values
    return X, y


def split_data(X, y, test_size=0.2, random_state=42):
    """
    Split data into training and testing sets
    
    Args:
        X (np.array): Feature matrix
        y (np.array): Target vector
        test_size (float): Proportion of data for testing
        random_state (int): Random seed for reproducibility
        
    Returns:
        tuple: (X_train, X_test, y_train, y_test)
    """
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )
    print(f"Data split: Training set = {len(X_train)} samples, Test set = {len(X_test)} samples")
    return X_train, X_test, y_train, y_test


def scale_features(X_train, X_test):
    """
    Scale features using StandardScaler
    
    Args:
        X_train (np.array): Training feature matrix
        X_test (np.array): Testing feature matrix
        
    Returns:
        tuple: (X_train_scaled, X_test_scaled, scaler object)
    """
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    return X_train_scaled, X_test_scaled, scaler


def get_feature_importance(model, feature_names):
    """
    Extract and format feature importance from trained model
    
    Args:
        model: Trained model with feature_importances_ attribute
        feature_names (list): List of feature names
        
    Returns:
        pd.DataFrame: Feature importance with feature names
    """
    importance = model.feature_importances_
    feature_importance_df = pd.DataFrame({
        'Feature': feature_names,
        'Importance': importance
    }).sort_values('Importance', ascending=False)
    return feature_importance_df
