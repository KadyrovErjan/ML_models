import streamlit as st
import requests

def check_titanic():
    st.title('Predict Titanic')

    api_url = 'http://127.0.0.1:8000/predict/titanic'

    p_class = st.number_input('Класс: ', value=0)
    gender = st.selectbox('Пол:', ['female', 'male'])
    age = st.number_input('Возраст:', value=0)
    sib_sb = st.number_input('Количество родс :', value=0)
    parch = st.number_input('Количество род :', value=0)
    fare = st.number_input('Стоимость билета: ')
    embarked = st.selectbox('Порт : ', ['C', 'S', 'Q'])

    data = {
        "p_class": p_class,
        "gender": gender,
        "age": age,
        "sib_sb": sib_sb,
        "parch": parch,
        "fare": fare,
        "embarked": embarked
    }

    if st.button("Проверка"):
        try:
            answer = requests.post(api_url, json=data, timeout=10)
            if answer.status_code == 200:
                result = answer.json()
                st.success(f"Результат: {result.get('result')}")
            else:
                st.error(f'Ошибка: {answer.status_code}')
        except requests.exceptions.RequestException:
            st.error('Не удалось подключиться к API')
