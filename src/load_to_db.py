import pandas as pd
from sqlalchemy import create_engine
import os

#  Using pg8000 driver instead of psycopg2 to avoid C++ build dependencies in Docker/Windows environment.
DB_URL = "postgresql+pg8000://user:password@localhost:5433/churn_db"

def load_data_to_postgres():
    print("Excel faylı oxunur...")
    
    # determining the path to the excel file
    base_dir = os.path.dirname(os.path.abspath(__file__))
    excel_path = os.path.join(base_dir, '../data/raw/telco.xlsx')
    
    if not os.path.exists(excel_path):
        print(f"Fayl tapılmadı: {excel_path}")
        # print the absolute path being searched
        print(f"Axtarılan tam yol: {os.path.abspath(excel_path)}")
        return

    try:
        df = pd.read_excel(excel_path)
        print(f"Excel yükləndi. Ölçü: {df.shape}")

        print("Bazaya qoşulur...")
        engine = create_engine(DB_URL)

        df.to_sql('customers', engine, if_exists='replace', index=False)
        print("UĞURLU! Bütün data PostgreSQL-ə yazıldı.")
        
    except Exception as e:
        print(f"Xəta baş verdi: {e}")

if __name__ == "__main__":
    load_data_to_postgres()