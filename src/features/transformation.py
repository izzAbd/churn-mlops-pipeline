import pandas as pd
import numpy as np


RENAME_MAPPING = {
    'SeniorCitizen': 'senior_citizen',
    'Partner': 'partner',
    'Dependents': 'dependents',
    'Tenure': 'tenure_months',
    'tenure': 'tenure_months',
    'PhoneService': 'phone_service',
    'MultipleLines': 'multiple_lines',
    'InternetService': 'internet_service',
    'OnlineSecurity': 'online_security',
    'OnlineBackup': 'online_backup',
    'DeviceProtection': 'device_protection',
    'TechSupport': 'tech_support',
    'StreamingTV': 'streaming_tv',
    'StreamingMovies': 'streaming_movies',
    'Contract': 'contract',
    'PaperlessBilling': 'paperless_billing',
    'PaymentMethod': 'payment_method',
    'MonthlyCharges': 'monthly_charges',
    'TotalCharges': 'total_charges',
    # Kiçik hərflər
    'seniorcitizen': 'senior_citizen',
    'onlinesecurity': 'online_security',
    'onlinebackup': 'online_backup',
    'deviceprotection': 'device_protection',
    'techsupport': 'tech_support',
    'streamingtv': 'streaming_tv',
    'streamingmovies': 'streaming_movies',
}

def standardize_columns(df):
    df = df.copy()
    df = df.rename(columns=RENAME_MAPPING)
    df.columns = df.columns.str.lower().str.replace(' ', '_')
    return df

def create_customer_segment(df):
    df = df.copy()
    # function to get code for LifeStage components

    def get_code(val, true_code, false_code):
        s = str(val).lower()
        if s in ['yes', 'true', '1', '1.0', '1']:
            return true_code
        return false_code

    # LifeStage 
    if 'senior_citizen' in df.columns:
        df['temp_snr'] = df['senior_citizen'].apply(lambda x: get_code(x, 'Snr', 'Yng'))
        df['temp_part'] = df['partner'].apply(lambda x: get_code(x, 'Part', 'Sngl'))
        df['temp_dep'] = df['dependents'].apply(lambda x: get_code(x, 'Dep', 'NoDep'))
        
        # create LifeStage by combining temp columns
        df['LifeStage'] = df['temp_snr'] + '_' + df['temp_part'] + '_' + df['temp_dep']
        
        # drop temp columns
        df = df.drop(columns=['temp_snr', 'temp_part', 'temp_dep'])
        
        # Merging some categories
        replace_dict = {'Snr_Sngl_Dep': 'Snr_Dep', 'Snr_Part_Dep': 'Snr_Dep'}
        df['LifeStage'] = df['LifeStage'].replace(replace_dict)

        # fillna with most common category
        df['LifeStage'] = df['LifeStage'].fillna('Yng_Sngl_NoDep').astype(str)
    
    # Number of active services
    services = ['online_security', 'online_backup', 'device_protection', 
                'tech_support', 'streaming_tv', 'streaming_movies']
    
    existing_services = [col for col in services if col in df.columns]
    
    if existing_services:
        # function to convert service value to 1/0
        def is_service_active(val):
            return 1 if str(val).lower() in ['yes', 'true', '1'] else 0
            
        # sum active services
        df['num_services'] = df[existing_services].applymap(is_service_active).sum(axis=1)
        
    return df

def clean_data(df):
    df = df.copy()
    
    # "No internet service" -> "No"
    cols_to_clean = ['online_security', 'online_backup', 'device_protection', 
                     'tech_support', 'streaming_tv', 'streaming_movies']
    
    for col in cols_to_clean:
        if col in df.columns:
            # replace values
            df[col] = df[col].replace({'No internet service': 'No'})

    ignore_cols = [
        'senior_citizen', 'partner', 'dependents', 
        'customerid', 'count', 'country', 'state', 'city', 
        'zip_code', 'lat_long', 'latitude', 'longitude', 
        'cltv', 'churn_label', 'churn_score', 'churn_reason',
        'total_charges'
    ]
    
    df = df.drop(columns=[c for c in ignore_cols if c in df.columns], errors='ignore')
    
    return df