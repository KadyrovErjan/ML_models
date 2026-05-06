from fastapi import APIRouter
import uvicorn
import joblib
from ..database.schema import DiabetesSchema



model = joblib.load('mysite/ml_models/diabet_model.pkl')
scaler = joblib.load('mysite/ml_models/diabet_scaler.pkl')

diabetes_router = APIRouter()

@diabetes_router.post('/diabetes',response_model=dict)
async  def check_diabetes_account(diabetes:DiabetesSchema):
    diabetes_dict = diabetes.dict()


    diabetes_data = list(diabetes_dict.values())
    scaled_data = scaler.transform([diabetes_data])
    predict = model.predict(scaled_data)[0]
    final_predict = 'YES' if predict == 1 else 'NO'
    return {'answer': final_predict}
