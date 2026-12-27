# Schedule API

Бэкенд проекта Schedule: справочники учебного заведения, данные учебных планов и пользовательские сессии. API предназначено для фронтенда управления расписанием.

Стек: Python, FastAPI, Pydantic, SQLAlchemy 2, PostgreSQL, Redis и Alembic. Версии зависимостей — в [requirements.txt](requirements.txt); настройки инструментов — в [pyproject.toml](pyproject.toml).

## Локальный запуск

API запускается на хосте, PostgreSQL и Redis — через Docker Compose. Выполнять команды из корня этого репозитория.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
# Создать .env по инструкции ниже, затем:
docker compose up -d
.\.venv\Scripts\python.exe -m alembic upgrade head
.\.venv\Scripts\python.exe -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Переменные окружения, требования и порядок проверки описаны в [инструкции запуска](docs/getting-started.md). Команды выше — последовательность подготовки.

После запуска: [Swagger UI](http://127.0.0.1:8000/docs), [ReDoc](http://127.0.0.1:8000/redoc), [OpenAPI](http://127.0.0.1:8000/openapi.json).

## Документация

- [Оглавление](docs/README.md) — выбор документа по задаче.
- [Архитектура](docs/architecture.md) — слои, зависимости и хранение данных.
- [Разработка](docs/development.md) — добавление домена, поля, фильтра и поиска.
- [Правила доменов](docs/domain-rules.md) — идентификаторы, обязательность и связи.
- [Контракты API](docs/api-conventions.md) — параметры, поиск, ответы и ошибки.
- [Авторизация](docs/auth.md) — cookie, Redis и роли.
- [История решений](docs/decisions.md) — принятые подходы и их причины.
- [Известные ограничения](docs/known-limitations.md) — что пока не реализовано или требует отдельной работы.

Инструкции для агентов — в [AGENTS.md](AGENTS.md). Секреты остаются в локальном `.env`, который исключён из Git.
