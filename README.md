# FAPI KR4 — контрольная работа №4

## Структура проекта

```text
FAPI_KR4/
├── main.py                 # приложение FastAPI, обработчики ошибок, маршруты
├── requirements.txt
├── docker-compose.yml      # PostgreSQL в Docker
├── alembic.ini
├── pytest.ini
├── .env.example            # шаблон переменных
├── app/
│   ├── database.py         # async engine, сессии, Base
│   ├── models.py           # SQLAlchemy-модели (Product)
│   ├── exceptions.py       # исключения
│   ├── inmemory_users.py   #  тест-API
│   ├── routers/
│   │   └── products.py     # GET /products
│   └── schemas/            # Pydantic: ошибки, регистрация
├── alembic/
│   ├── env.py
│   └── versions/           # миграции
├── scripts/
│   └── seed_products.py    # две строки после первой миграции
└── tests/                  # pytest
```

## Требования

- Python 3.11+
- Docker / Docker Compose

## Как запустить

1. Скопируйте переменные окружения и при необходимости поправьте порт:

   ```bash
   cp .env.example .env
   ```

2. PostgreSQL в docker-compose:

   ```bash
   docker compose up -d
   ```

3. Зависимости и миграции:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt

   alembic upgrade a1b2c3d4e001
   python scripts/seed_products.py
   alembic upgrade head
   ```

   Либо сразу `alembic upgrade head` на пустой БД (таблица создастся с полем `description` без промежуточного сида).

4. Запуск приложения:

   ```bash
   uvicorn main:app --reload
   ```

   Документация API: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Проверка по заданиям

| Задание  | Что смотреть                                                                                                                                            |
| -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **9.1**  | После шагов миграций в БД есть таблица `products`, два сида (если запускали скрипт), поле `description` NOT NULL. `GET /products`, `GET /products/{id}` |
| **10.1** | `GET /examples/rule?ready=false` → 400 и тело `{"code":"rule_violation",...}`; `GET /examples/resource/1` → 404                                         |
| **10.2** | `POST /register` с JSON; неверные данные → 422 и формат из `ValidationErrorResponse`                                                                    |
| **11.1** | `pytest` — синхронные тесты с `TestClient`                                                                                                              |
| **11.2** | В `tests/test_async_users.py` — `httpx.AsyncClient` + `ASGITransport`, `Faker`, изоляция через `dependency_overrides`                                   |

## Тесты

```bash
pytest
```

Тесты не требуют PostgreSQL — БД-эндпоинты не вызываются, DATABASE_URL не нужен.
