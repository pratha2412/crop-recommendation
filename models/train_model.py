"""
Model Training Script
Trains a Random Forest Classifier for crop recommendation using the provided dataset
"""

import sys
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.preprocessing import LabelEncoder
import joblib
import warnings

# Add parent directory to path to import utils
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.preprocessing import load_dataset, clean_data, encode_labels, prepare_features, split_data
from utils.visualization import create_feature_importance_chart, create_confusion_matrix_heatmap
from utils.helpers import get_soil_health_indicator

warnings.filterwarnings('ignore')

# Configuration
DATASET_PATH = '../Crop_recommendation.csv'
MODEL_SAVE_PATH = 'crop_model.pkl'
FEATURE_COLUMNS = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
LABEL_COLUMN = 'label'


def main():
    """
    Main function to train the crop recommendation model
    """
    print("=" * 80)
    print("AI-BASED SMART IRRIGATION AND CROP RECOMMENDATION SYSTEM")
    print("Model Training Pipeline")
    print("=" * 80)
    print()
    
    # Step 1: Load Dataset
    print("Step 1: Loading Dataset...")
    df = load_dataset(DATASET_PATH)
    if df is None:
        print("Error: Could not load dataset. Exiting...")
        return
    
    print(f"Dataset Shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    print(f"\nFirst 5 rows:")
    print(df.head())
    print()
    
    # Step 2: Clean Data
    print("Step 2: Cleaning Data...")
    df = clean_data(df)
    print(f"Dataset after cleaning: {df.shape}")
    print()
    
    # Step 3: Encode Labels
    print("Step 3: Encoding Labels...")
    df, label_encoder = encode_labels(df, LABEL_COLUMN)
    print(f"Number of crop classes: {len(label_encoder.classes_)}")
    print(f"Crop classes: {label_encoder.classes_}")
    print()
    
    # Step 4: Prepare Features
    print("Step 4: Preparing Features...")
    X, y = prepare_features(df, FEATURE_COLUMNS, LABEL_COLUMN)
    print(f"Feature matrix shape: {X.shape}")
    print(f"Target vector shape: {y.shape}")
    print()
    
    # Step 5: Split Data
    print("Step 5: Splitting Data...")
    X_train, X_test, y_train, y_test = split_data(X, y, test_size=0.2, random_state=42)
    print()
    
    # Step 6: Train Model
    print("Step 6: Training Random Forest Classifier...")
    rf_model = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        max_depth=10,
        min_samples_split=5,
        min_samples_leaf=2,
        n_jobs=-1
    )
    
    rf_model.fit(X_train, y_train)
    print("Model training completed!")
    print()
    
    # Step 7: Evaluate Model
    print("Step 7: Evaluating Model...")
    
    # Predictions
    y_train_pred = rf_model.predict(X_train)
    y_test_pred = rf_model.predict(X_test)
    
    # Accuracy
    train_accuracy = accuracy_score(y_train, y_train_pred)
    test_accuracy = accuracy_score(y_test, y_test_pred)
    
    print(f"Training Accuracy: {train_accuracy:.4f} ({train_accuracy*100:.2f}%)")
    print(f"Test Accuracy: {test_accuracy:.4f} ({test_accuracy*100:.2f}%)")
    print()
    
    # Classification Report
    print("Classification Report:")
    print(classification_report(y_test, y_test_pred, target_names=label_encoder.classes_))
    print()
    
    # Confusion Matrix
    cm = confusion_matrix(y_test, y_test_pred)
    print("Confusion Matrix:")
    print(cm)
    print()
    
    # Step 8: Feature Importance
    print("Step 8: Analyzing Feature Importance...")
    feature_importance = pd.DataFrame({
        'Feature': FEATURE_COLUMNS,
        'Importance': rf_model.feature_importances_
    }).sort_values('Importance', ascending=False)
    
    print("Feature Importance:")
    print(feature_importance)
    print()
    
    # Step 9: Save Model
    print("Step 9: Saving Model...")
    model_data = {
        'model': rf_model,
        'label_encoder': label_encoder,
        'feature_columns': FEATURE_COLUMNS,
        'accuracy': test_accuracy,
        'feature_importance': feature_importance
    }
    
    joblib.dump(model_data, MODEL_SAVE_PATH)
    print(f"Model saved successfully to: {MODEL_SAVE_PATH}")
    print()
    
    # Step 10: Visualizations
    print("Step 10: Creating Visualizations...")
    
    # Feature Importance Plot
    plt.figure(figsize=(10, 6))
    sns.barplot(x='Importance', y='Feature', data=feature_importance, palette='viridis')
    plt.title('Feature Importance - Crop Recommendation Model')
    plt.xlabel('Importance Score')
    plt.ylabel('Features')
    plt.tight_layout()
    plt.savefig('../assets/feature_importance.png', dpi=300, bbox_inches='tight')
    print("Feature importance plot saved to: ../assets/feature_importance.png")
    
    # Confusion Matrix Heatmap
    plt.figure(figsize=(12, 10))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=label_encoder.classes_,
                yticklabels=label_encoder.classes_)
    plt.title('Confusion Matrix - Crop Recommendation Model')
    plt.xlabel('Predicted Label')
    plt.ylabel('True Label')
    plt.tight_layout()
    plt.savefig('../assets/confusion_matrix.png', dpi=300, bbox_inches='tight')
    print("Confusion matrix saved to: ../assets/confusion_matrix.png")
    plt.close('all')
    print()
    
    # Step 11: Test Prediction
    print("Step 11: Testing Prediction with Sample Data...")
    sample_input = np.array([[90, 42, 43, 20.88, 82.00, 6.50, 202.94]])
    sample_prediction = rf_model.predict(sample_input)
    predicted_crop = label_encoder.inverse_transform(sample_prediction)[0]
    prediction_proba = rf_model.predict_proba(sample_input)
    confidence = np.max(prediction_proba)
    
    print(f"Sample Input: N=90, P=42, K=43, Temp=20.88°C, Humidity=82%, pH=6.50, Rainfall=202.94mm")
    print(f"Predicted Crop: {predicted_crop}")
    print(f"Confidence: {confidence:.4f} ({confidence*100:.2f}%)")
    print()
    
    # Final Summary
    print("=" * 80)
    print("MODEL TRAINING COMPLETED SUCCESSFULLY!")
    print("=" * 80)
    print(f"Model Accuracy: {test_accuracy:.4f} ({test_accuracy*100:.2f}%)")
    print(f"Number of Crop Classes: {len(label_encoder.classes_)}")
    print(f"Model Saved: {MODEL_SAVE_PATH}")
    print("=" * 80)
    print()
    print("Next Steps:")
    print("1. Run the Streamlit application: streamlit run app.py")
    print("2. Use the crop recommendation feature")
    print("3. Monitor the smart irrigation dashboard")
    print("=" * 80)


if __name__ == "__main__":
    main()
