from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sys
import os

# this is to ensure that src module can be found
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.modeling.predict import make_prediction

# create FastAPI instance
app = FastAPI(title="Churn Prediction API", version="1.0")

# using Pydantic to define the data model for input

class CustomerData(BaseModel):
    gender: str
    senior_citizen: int
    partner: str
    dependents: str
    tenure: int
    phone_service: str
    multiple_lines: str
    internet_service: str
    online_security: str
    online_backup: str
    device_protection: str
    tech_support: str
    streaming_tv: str
    streaming_movies: str
    contract: str
    paperless_billing: str
    payment_method: str
    monthly_charges: float
    total_charges: float

#  Endpoints 

@app.get("/")
def home():
    return {"message": "Churn Prediction API işləyir! 🚀"}

@app.post("/predict")
def predict_churn(customer: CustomerData):
    try:
        # Pydantic modelini dict-ə çeviririk
        customer_dict = customer.dict()
        
        # Proqnozlaşdırma funksiyasını çağırırıq
        result = make_prediction(customer_dict)
        
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# To run the app, use the command:
# uvicorn api.app:app --reload