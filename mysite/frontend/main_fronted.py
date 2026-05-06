import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0,str(ROOT))


import streamlit as st
from mysite.frontend.house_front import check_house
from mysite.frontend.titanic_fronted import check_titanic
from mysite.frontend.student_fronted import check_student
from mysite.frontend.bank_fronted import check_bank
from mysite.frontend.avacado_fronted import check_avocado
from mysite.frontend.diabet_fronted import check_diabet


with st.sidebar:
    name  = st.radio('ML models',['Info','House','Student','Titanic','Avacado','Diabets','Bank'])

if name == 'Info':
    st.title('Welcome')
    st.text('Student - предсказание успеваемости студентов')
    st.text('Titanic - предсказание выживаемости на Титанике')
    st.text('House - предсказание стоимости недвижимости')
    st.text('Diabetes - диагностика диабета')
    st.text('Avocado - предсказание цен на авокадо')


elif name == 'House':
    check_house()
elif name == 'Titanic':
    check_titanic()
elif name == 'Student':
    check_student()
elif name == 'Bank':
    check_bank()
elif name == 'Avocado':
    check_avocado()
elif name == 'Diabets':
    check_diabet()