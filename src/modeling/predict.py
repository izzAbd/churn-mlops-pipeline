import pandas as pd
import joblib
import os
import sys
import numpy as np

# Yolu tanıdırıq
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(current_dir, '../../'))
if project_root not in sys.path:
    sys.path.append(project_root)

# DİQQƏT: standardize_columns funksiyasını da import edirik
from src.features.transformation import create_customer_segment, clean_data, standardize_columns

# Modelin yolu
MODEL_PATH = os.path.join(project_root, 'models', 'churn_pipeline_v1.joblib')
model_pipeline = None

def load_model():
    global model_pipeline
    if model_pipeline is None:
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(f"Model faylı tapılmadı: {MODEL_PATH}")
        model_pipeline = joblib.load(MODEL_PATH)
    return model_pipeline

def make_prediction(customer_data: dict):
    model = load_model()
    
    # 1. Dict -> DataFrame
    df = pd.DataFrame([customer_data])
    
    # 2. Standartlaşdırma (Vacib addım!)
    df = standardize_columns(df)
    
    # 3. Feature Engineering & Cleaning
    df = create_customer_segment(df)
    df = clean_data(df)
    
    # 4. MƏCBURİ TİP DƏYİŞDİRMƏ (Bug Fix) 🛠️
    # Modelin gözlədiyi rəqəmsal sütunları float tipinə çeviririk
    numeric_cols_model = ['tenure_months', 'monthly_charges', 'num_services']
    
    for col in numeric_cols_model:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
    
    
    print("\n" + "="*50)
    print("🕵️‍♂️ DEBUG: MODELƏ GİRƏN DATANIN ANALİZİ")
    print("="*50)
    
    # 1. Datanın özü
    print("\n1. Data Nümunəsi (Dictionary):")
    print(df.iloc[0].to_dict())

    # 2. Tiplər (ƏN VACİB)
    print("\n2. Sütun Tipləri (Dtypes):")
    print(df.dtypes)
    
    print("="*50 + "\n")
    # --- 🔍 DEBUG END ---
    # 5. Proqnoz
    
    
    
    try:
        # Debug: Modelə girən datanın tiplərinə baxaq
        # print("Datanın tipləri:\n", df.dtypes) 
        
        probability = model.predict_proba(df)[0, 1]
    except Exception as e:
        print("\n❌ Model proqnoz verərkən xəta oldu!")
        print("Modelə gedən DataFrame:\n", df.head())
        print("Sütun Tipləri:\n", df.dtypes)
        raise e
    
    # Threshold 0.5
    churn_prediction = bool(probability >= 0.5)
    
    return {
        "churn_prediction": churn_prediction, 
        "churn_probability": round(probability, 4)
    }

if __name__ == "__main__":
    # Test Data
    sample_customer = {
        "gender": "Female",
        "senior_citizen": 0,
        "partner": "Yes",
        "dependents": "No",
        "tenure_months": 1,
        "phone_service": "No",
        "multiple_lines": "No phone service",
        "internet_service": "DSL",
        "online_security": "No",
        "online_backup": "Yes",
        "device_protection": "No",
        "tech_support": "No",
        "streaming_tv": "No",
        "streaming_movies": "No",
        "contract": "Month-to-month",
        "paperless_billing": "Yes",
        "payment_method": "Electronic check",
        "monthly_charges": 29.85,
        "total_charges": 29.85
    }
    try:
        print(f"Model yolu: {MODEL_PATH}")
        result = make_prediction(sample_customer)
        print("\n✅ UĞURLU NƏTİCƏ:")
        print(result)
    except Exception as e:
        print(f"\n❌ XƏTA: {e}")