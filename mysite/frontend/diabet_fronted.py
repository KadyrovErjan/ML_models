import streamlit as st
import requests

def check_diabet():
    st.title('Diabet Project')

    api_url = 'http://127.0.0.1:8000/diabetes'

    pregnancies = st.number_input('Количество беременностей', value=0, step=1)
    glucose = st.number_input('Уровень глюкозы', )
    bloodPressure = st.number_input('давление крова')
    skin_Thickness = st.number_input('Толщина кожной складки')
    insulin = st.number_input('Уровень инсулина', )
    BMI = st.number_input('индекс массы тела', )
    diabetesPedigreeFunction = st.number_input('наследственный фактор')
    age = st.number_input('Возраст', min_value=0.0, max_value=100.0, value=20.0, step=1.0)

    diabet_data = {
        'pregnancies': pregnancies,
        'glucose': glucose,
        'bloodPressure': bloodPressure,
        'skinThickness': skin_Thickness,
        'insulin': insulin,
        'BMI': BMI,
        'diabetesPedigreeFunction': diabetesPedigreeFunction,
        'age': age
    }

    if st.button('Проверка'):
        try:
            answer = requests.post(api_url, json=diabet_data, timeout=10)
            if answer.status_code == 200:
                result = answer.json()
                # st.success(f'Peзультат: {result.get('answer')}')
                st.json(result)
            else:
                st.error(f'Omn6ka: {answer.status_code}')
        except requests.exceptions.RequestException:
            st.error(f'Не удалось подключиться  к API:')