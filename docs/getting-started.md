# Локальный запуск

## Модель окружения

Команды выполняются из корня `Schedule-api`. Предполагаются Python 3.13 и работающий Docker с Compose. Python 3.13 соответствует `target-version` Ruff; отдельный диапазон поддерживаемых версий Python в проекте пока не объявлен.

Compose поднимает только PostgreSQL и Redis. API работает отдельным процессом на хосте. Адреса подключений в [config.py](../app/core/config.py) используют `127.0.0.1`; перенос API в контейнер потребует другого сетевого конфига.

## 1. Python

Windows / PowerShell:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Linux/macOS: создать окружение через `python3.13 -m venv .venv`, затем использовать `.venv/bin/python` вместо `.\.venv\Scripts\python.exe`. Активация окружения необязательна, если указывать путь к его интерпретатору.

## 2. Переменные окружения

Создай `.env` в корне. Настоящие значения не коммитятся. Имена берутся из [Settings](../app/core/config.py) и [docker-compose.yaml](../docker-compose.yaml):

| Имя | Назначение |
|---|---|
| `DB_CONTAINER_NAME` | Обязательное поле Settings; сейчас не используется при построении URL, а имя контейнера в Compose задано явно |
| `DB_NAME` | Имя базы PostgreSQL |
| `DB_PORT` | Порт PostgreSQL на хосте; порт внутри контейнера — 5432 |
| `DB_USER` | Пользователь PostgreSQL |
| `DB_PASS` | Пароль PostgreSQL |
| `POSTGRES_VERSION` | Тег образа PostgreSQL для Compose |
| `REDIS_PASSWORD` | Пароль Redis |
| `REDIS_SESSIONS_PORT` | Порт Redis на хосте; внутри контейнера — 6379 |
| `REDIS_VERSION` | Тег образа Redis для Compose |

Настройки Python и Compose должны использовать один и тот же `.env`. Теги образов выбираются для окружения; при существующем томе PostgreSQL нельзя произвольно менять его major-версию. Пароли в текущих URL подставляются строкой: символы, требующие URL-кодирования, требуют корректировки сборки URL, а не копирования рабочего пароля в документацию.

## 3. Хранилища и миграции

```powershell
docker compose up -d
docker compose ps
.\.venv\Scripts\python.exe -m alembic current
.\.venv\Scripts\python.exe -m alembic upgrade head
```

Дождись готовности PostgreSQL перед запуском Alembic. Конфигурация миграций: [alembic.ini](../alembic.ini), код окружения: [env.py](../app/db/alembic/env.py). Alembic использует синхронный драйвер `psycopg2`, API — асинхронный `asyncpg`.

Миграции — явный шаг подготовки БД, API не применяет их при старте. `upgrade head` изменяет схему базы. Проверяй выбранное окружение перед выполнением.

## 4. API

```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Альтернатива — `.\.venv\Scripts\python.exe main.py`, где уже задан тот же локальный адрес и reload.

- Swagger UI: `http://127.0.0.1:8000/docs`.
- ReDoc: `http://127.0.0.1:8000/redoc`.
- JSON-схема: `http://127.0.0.1:8000/openapi.json`.

## 5. Быстрая проверка

В Swagger UI запроси `GET /buildings?page=1&limit=20`. Пустой список на новой базе допустим. Затем можно создать корпус `{"number": 1}`: город и адрес необязательны, активность сервис по умолчанию устанавливает в `true`.

Работа Swagger UI подтверждает загрузку приложения, но сама по себе не проверяет подключение к БД. Для Redis проверь отдельный сценарий входа из [документа авторизации](auth.md).

## Инструменты разработчика и остановка

Ruff не включён в `requirements.txt`; при необходимости установи его отдельно: `.\.venv\Scripts\python.exe -m pip install ruff`. Параметры находятся в [pyproject.toml](../pyproject.toml).

API останавливается через Ctrl+C. `docker compose stop` останавливает хранилища, сохраняя тома. Для обычной остановки удаление томов не требуется.

Список конкретных проблем запуска — в [известных ограничениях](known-limitations.md).
