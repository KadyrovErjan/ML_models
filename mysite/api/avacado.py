from fastapi import APIRouter
import joblib
from ..database.schema import AvocadoSchema

model = joblib.load('mysite/ml_models/avocado_model.pkl')
scaler = joblib.load('mysite/ml_models/avocado_scaler.pkl')

avocado_router = APIRouter(prefix='/predict',tags=['Avocado'])

color_category_list = ['dark green', 'green', 'purple']


@avocado_router.post('/avocado')
async  def predict_avocado(avocado:AvocadoSchema):
    avocado_dict = avocado.dict()

    color_category = avocado_dict.pop('color_category')
    color_category_1_0 = [
        1 if color_category == i else 0 for i in color_category_list
    ]

    avocado_data = list(avocado_dict.values()) + color_category_1_0
    scaler_data = scaler.transform([avocado_data])
    predict = model.predict(scaler_data)[0]
    if predict == 0:
        final_predict = 'hard'
    elif predict == 1:
        final_predict = 'pre-conditioned'
    elif predict == 2:
        final_predict = 'breaking'
    elif predict == 3:
        final_predict = 'firm-ripe'
    elif predict == 4:
        final_predict = 'ripe'

    return {'answer':final_predict}
