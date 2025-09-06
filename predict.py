from fastapi import  APIRouter
from pydantic import BaseModel
import joblib

scaler = joblib.load('scaler (7).pkl')
model = joblib.load('model (7).pkl')
telecom_router = APIRouter(prefix='/telecom',tags=['telecom'])

tel = {
    'InternetService':  ['DSL' 'Fiber optic' 'No'],
    'OnlineSecurity':  ['No' 'Yes' 'No internet service'],
    'TechSupport':  ['No' 'Yes' 'No internet service'],
    'Contract':  ['Month-to-month' 'One year' 'Two year']
}

class TelecomSchema(BaseModel):
    tenure: int
    InternetService: str
    OnlineSecurity: str
    TechSupport: str
    Contract: str
    MonthlyCharges: float
    TotalCharges: float

@telecom_router.post('/predict/')
async def telecom(telecom: TelecomSchema):
    telecom_dict = telecom.dict()

    new_internet = telecom_dict.pop('InternetService')
    new_internet0_1 = [
        1 if new_internet == i else 0 for i in new_internet
    ]
    new_online = telecom_dict.pop('OnlineSecurity')
    new_online0_1 = [
        1 if new_online == i else 0 for i in new_online
    ]
    new_tech = telecom_dict.pop('TechSupport')
    new_tech0_1 = [
        1 if new_tech == i else 0 for i in new_tech
    ]
    new_contract = telecom_dict.pop('Contract')
    new_contract0_1 = [
        1 if new_contract == i else 0 for i in new_contract
    ]

    features = (new_internet0_1
                +new_online0_1
                +new_tech0_1
                +new_contract0_1
    )

    scaled_data = scaler.transform([features])
    proba = model.predict_proba(scaled_data)[0]

    return {"churn": bool(pred), "probability": int(proba)}

