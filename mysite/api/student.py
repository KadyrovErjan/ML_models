from fastapi import APIRouter
import joblib
from ..database.schema import StudentShema

model = joblib.load('mysite/ml_models/model (1).pkl')
scaler = joblib.load('mysite/ml_models/scaler (1).pkl')

student_router = APIRouter(prefix='/predict',tags=['Student'])


@student_router.post('/student')
async def student_predict(student: StudentShema):
    student_dict = student.dict()

    gender = student_dict.pop('gender')
    gender1_0 = [
        1 if gender == 'male' else 0
    ]

    race = student_dict.pop('race_ethnicity')
    race1_0 = [
        1 if race == 'group B' else 0,
        1 if race == 'group C' else 0,
        1 if race == 'group D' else 0,
        1 if race == 'group E' else 0
    ]

    parental = student_dict.pop('parental')
    parental1_0 = [
        1 if parental == "bachelor's degree" else 0,
        1 if parental == "high school" else 0,
        1 if parental == "master's degree" else 0,
        1 if parental == "some college" else 0,
        1 if parental == "some high school" else 0
    ]


    lunch = student_dict.pop('lunch')
    lunch1_0 = [
        1 if lunch == 'standard' else 0 ,

    ]

    test = student_dict.pop('test')
    test1_0 = [
        1 if test == 'none' else 0
    ]

    data = list(student_dict.values()) + gender1_0 + race1_0 + parental1_0 + lunch1_0 + test1_0
    scaler_data = scaler.transform([data])
    predict = model.predict(scaler_data)[0]
    return {'Writing_score': round(predict, 2)}
