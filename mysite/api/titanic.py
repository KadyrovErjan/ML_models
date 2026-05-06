from fastapi import APIRouter
import joblib
from ..database.schema import PersonShema

model = joblib.load('mysite/ml_models/titanic_model (2).pkl')
scaler = joblib.load('mysite/ml_models/scaler_titanic.pkl')

titanic_router = APIRouter(prefix='/predict',tags=['titanic'])


@titanic_router.post('/titanic')
async def predict_person(person:PersonShema):
    person_dict = person.dict()

    gender = person_dict.pop('gender')
    gender1_0 = [
        1 if gender == 'female' else 0
    ]

    embarked = person_dict.pop('embarked')
    embarked1_0 = [
        1 if embarked == 'Q' else 0,
        1 if embarked == 'S' else 0,
    ]

    person_data = list(person_dict.values()) + gender1_0 + embarked1_0
    scaler_data = scaler.transform([person_data])
    predict = model.predict(scaler_data)[0]
    return {'result': 'alive' if int(predict) == 1 else 'not alive'}

