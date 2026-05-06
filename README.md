# 🤖 ML Models API

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Uvicorn](https://img.shields.io/badge/Uvicorn-ASGI-499848?style=for-the-badge&logo=gunicorn&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)

**Коллекция ML-моделей, объединённых в единый REST API на базе FastAPI**

</div>

---

## 📖 О проекте

**ML Models API** — это веб-сервис, предоставляющий доступ к шести обученным моделям машинного обучения через единый REST API. Каждая модель решает свою задачу предсказания: от цен на недвижимость до выживаемости на Титанике.

Проект построен на **FastAPI** с асинхронным сервером **Uvicorn** и идеально подходит как для учебных целей, так и для демонстрации навыков работы с ML в production-среде.

---

## 🧠 Доступные модели

| Модель | Маршрут | Описание |
|--------|---------|----------|
| 🏠 **House Price** | `/house/predict` | Предсказание стоимости недвижимости |
| 🥑 **Avocado** | `/avocado/predict` | Прогноз цен на авокадо |
| 🏦 **Bank** | `/bank/predict` | Классификация банковских клиентов |
| 💉 **Diabetes** | `/diabet/predict` | Диагностика диабета |
| 🎓 **Student** | `/student/predict` | Предсказание успеваемости студентов |
| 🚢 **Titanic** | `/titanic/predict` | Предсказание выживаемости на Титанике |

---

## 🗂️ Структура проекта

```
ML_models/
│
├── main.py               # Точка входа — FastAPI-приложение
│
└── mysite/
    └── api/
        ├── house.py      # Роутер: цены на жильё
        ├── avacado.py    # Роутер: цены на авокадо
        ├── bank.py       # Роутер: банковская классификация
        ├── diabet.py     # Роутер: диагностика диабета
        ├── student.py    # Роутер: успеваемость студентов
        └── titanic.py    # Роутер: выживаемость на Титанике
```

---

## ⚙️ Установка и запуск

### 1. Клонировать репозиторий

```bash
git clone https://github.com/KadyrovErjan/ML_models.git
cd ML_models
```

### 2. Создать виртуальное окружение

```bash
python -m venv venv

# Linux / macOS
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3. Установить зависимости

```bash
pip install -r requirements.txt
```

### 4. Запустить сервер

```bash
python main.py
```

Сервер будет доступен по адресу: **http://127.0.0.1:8000**

---

## 📡 Использование API

### Интерактивная документация

После запуска откройте в браузере:

- **Swagger UI** → [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc** → [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

### Пример запроса (cURL)

```bash
curl -X POST "http://127.0.0.1:8000/titanic/predict" \
     -H "Content-Type: application/json" \
     -d '{"pclass": 1, "sex": "female", "age": 28, "sibsp": 0, "parch": 0, "fare": 100.0}'
```

### Пример ответа

```json
{
  "prediction": 1,
  "probability": 0.94,
  "label": "Survived"
}
```

---

## 🛠️ Технологии

- **[FastAPI](https://fastapi.tiangolo.com/)** — современный, быстрый веб-фреймворк для построения API
- **[Uvicorn](https://www.uvicorn.org/)** — молниеносный ASGI-сервер
- **[scikit-learn](https://scikit-learn.org/)** — библиотека машинного обучения
- **[Pandas](https://pandas.pydata.org/)** — обработка и анализ данных
- **[NumPy](https://numpy.org/)** — вычисления с массивами

---

## 👤 Автор

**Erjan Kadyrov**

[![GitHub](https://img.shields.io/badge/GitHub-KadyrovErjan-181717?style=flat-square&logo=github)](https://github.com/KadyrovErjan)

---

<div align="center">
  <sub>Сделано с ❤️ и Python</sub>
</div>
