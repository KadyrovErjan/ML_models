from fastapi import FastAPI
import uvicorn
from mysite.api import house, avacado, bank, diabet, student, titanic


all_models_app = FastAPI()
all_models_app.include_router(house.predict_router)
all_models_app.include_router(avacado.avocado_router)
all_models_app.include_router(bank.bank_router)
all_models_app.include_router(diabet.diabetes_router)
all_models_app.include_router(student.student_router)
all_models_app.include_router(titanic.titanic_router)

if __name__ == '__main__':
    uvicorn.run(all_models_app, host='127.0.0.1', port=8000)
