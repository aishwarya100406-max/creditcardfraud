import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.metrics import classification_report, roc_auc_score, confusion_matrix
from imblearn.over_sampling import SMOTE
import joblib
import os

def load_data(filepath='data/creditcard.csv'):
    """Load credit card transaction data"""
    df = pd.read_csv(filepath)
    return df

def preprocess_data(df):
    """Preprocess and split data"""
    X = df.drop('Class', axis=1)
    y = df['Class']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    return X_train, X_test, y_train, y_test

def handle_imbalance(X_train, y_train):
    """Apply SMOTE to handle class imbalance"""
    smote = SMOTE(random_state=42)
    X_resampled, y_resampled = smote.fit_resample(X_train, y_train)
    print(f"Original dataset shape: {X_train.shape}")
    print(f"Resampled dataset shape: {X_resampled.shape}")
    return X_resampled, y_resampled

def train_random_forest(X_train, y_train):
    """Train Random Forest model"""
    rf_model = RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        random_state=42,
        n_jobs=-1
    )
    rf_model.fit(X_train, y_train)
    return rf_model

def train_xgboost(X_train, y_train):
    """Train XGBoost model"""
    xgb_model = XGBClassifier(
        n_estimators=100,
        max_depth=6,
        learning_rate=0.1,
        random_state=42,
        eval_metric='logloss'
    )
    xgb_model.fit(X_train, y_train)
    return xgb_model

def evaluate_model(model, X_test, y_test, model_name):
    """Evaluate model performance"""
    y_pred = model.predict(X_test)
    y_pred_proba = model.predict_proba(X_test)[:, 1]
    
    print(f"\n{'='*50}")
    print(f"{model_name} Results")
    print(f"{'='*50}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    print(f"\nROC-AUC Score: {roc_auc_score(y_test, y_pred_proba):.4f}")
    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))
    
    return roc_auc_score(y_test, y_pred_proba)

def main():
    # Create directories
    os.makedirs('models', exist_ok=True)
    os.makedirs('data', exist_ok=True)
    
    print("Loading data...")
    df = load_data()
    
    print("Preprocessing data...")
    X_train, X_test, y_train, y_test = preprocess_data(df)
    
    print("\nHandling class imbalance with SMOTE...")
    X_train_resampled, y_train_resampled = handle_imbalance(X_train, y_train)
    
    print("\nTraining Random Forest...")
    rf_model = train_random_forest(X_train_resampled, y_train_resampled)
    rf_score = evaluate_model(rf_model, X_test, y_test, "Random Forest")
    
    print("\nTraining XGBoost...")
    xgb_model = train_xgboost(X_train_resampled, y_train_resampled)
    xgb_score = evaluate_model(xgb_model, X_test, y_test, "XGBoost")
    
    # Save best model
    best_model = xgb_model if xgb_score > rf_score else rf_model
    best_model_name = "XGBoost" if xgb_score > rf_score else "Random Forest"
    
    joblib.dump(best_model, 'models/fraud_detector.pkl')
    print(f"\n✓ Best model ({best_model_name}) saved to models/fraud_detector.pkl")

if __name__ == "__main__":
    main()
