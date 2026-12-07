# Практическая работа 6 — FastAPI и Pydantic

API хранит оценки студентов и книги в обычных списках Python. Данные не сохраняются после перезапуска.

**Технологии:** Python, FastAPI, Pydantic, Uvicorn.

Создание и активация окружения:-

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

В macOS/Linux используйте `source .venv/bin/activate`.

Запуск сервера:

```sh
uvicorn main:app --reload --port 8000
```

Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).
