from fastapi import APIRouter
import joblib
from ..database.schema import BankSchema


model = joblib.load('mysite/ml_models/bank_model (1).pkl')
scaler = joblib.load('mysite/ml_models/bank_scaler (1).pkl')

bank_router = APIRouter(prefix='/predict',tags=['bank'])

gender_list = ['male']
education_list = ['Bachelor', 'Doctorate', 'High School', 'Master']
ownership_list = ['OTHER', 'OWN', 'RENT']
loan_intent_list = ['EDUCATION', 'HOMEIMPROVEMENT', 'MEDICAL', 'PERSONAL', 'VENTURE']
previous_list = ['Yes']


@bank_router.post( '/bank', response_model=dict)
async def check_bank_account(bank: BankSchema):
    bank_dict = bank.dict()

    person_gender = bank_dict.pop('person_gender')
    person_gender_1_0 = [
        1 if person_gender == i else 0 for i in gender_list

    ]

    person_education = bank_dict.pop('person_education')
    person_education_1_0 = [
        1 if person_education == i else 0 for i in education_list
    ]

    home = bank_dict.pop('person_home_ownership')
    home_1_0 = [
        1 if home == i else 0 for i in ownership_list
    ]

    loan_intent = bank_dict.pop('loan_intent')
    loan_intent_1_0 = [
        1 if loan_intent == i else 0 for i in loan_intent_list

    ]

    previous = bank_dict.pop("previous_loan_defaults_on_file")
    previous_1_0 = [
        1 if previous == i else 0 for i in previous_list
    ]

    bank_data = list(bank_dict.values()) + person_gender_1_0 + person_education_1_0 + home_1_0 + loan_intent_1_0 + previous_1_0
    scaled_data = scaler.transform([bank_data])
    predict = model.predict(scaled_data)[0]
    final_predict = 'Approved' if predict == 1 else 'Rejected'
    return {'answer': final_predict}
