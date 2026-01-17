import pandas as pd
import os
import sys
from sqlalchemy import create_engine

# --- PATH HACK ---
current_dir = os.path.dirname(os.path.abspath(__file__)) 
project_root = os.path.abspath(os.path.join(current_dir, '..'))

if project_root not in sys.path:
    sys.path.append(project_root)

# --- IMPORT ---
try:
    from src.features.transformation import standardize_columns, create_customer_segment, clean_data
except ImportError as e:
    print("\n XƏTA: src modulu tapılmır!")
    raise e

def main():
    
    output_path = os.path.join(project_root, 'data/processed/telco_clean.csv')
    
    
    db_url = "postgresql+pg8000://user:password@localhost:5433/churn_db"
    
    try:
        print("🔌 Databazadan oxunur (SQL)...")
        engine = create_engine(db_url)
        query = "SELECT * FROM customers"
        df = pd.read_sql(query, engine)
        print(f"✅ Data SQL-dən oxundu. Ölçü: {df.shape}")
        
    except Exception as e:
        print("SQL-dən oxumaq alınmadı. Docker işləyir?")
        raise e
    
    print("Transforming data...")
    
    
    df = standardize_columns(df)
    
    
    if 'total_charges' in df.columns:
        df['total_charges'] = pd.to_numeric(df['total_charges'], errors='coerce')
        df = df.dropna(subset=['total_charges'])
    
    
    df = create_customer_segment(df)
    
    
    df = clean_data(df)
    
    # saveing cleaned data
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    
    print(f"✅ Uğurlu! Təmiz data bura yazıldı: {output_path}")
    print(f"Sətir sayı: {df.shape[0]}")

if __name__ == "__main__":
    main()