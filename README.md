# 30 Days of Python

Учебный репозиторий для системного изучения Python — от базового синтаксиса до асинхронных API, работы с базами данных, очередями сообщений и фоновых задач.

Проект построен как набор небольших самостоятельных примеров и мини‑проектов. Файлы можно запускать по одному и использовать как шпаргалку при переходе с Java на Python.

## Что изучается

| Направление | Что реализовано |
| --- | --- |
| Python Core | типы данных, арифметика, строки, срезы, распаковка, comprehensions |
| Коллекции и файлы | `list`, `tuple`, `dict`, `set`, обработка исключений, чтение и запись файлов |
| ООП | классы, наследование, инкапсуляция, dunder‑методы, context manager |
| Functional Python | `lambda`, `map`, `filter`, `reduce`, декораторы, генераторы, ленивые вычисления |
| Concurrency | `threading`, `asyncio`, tasks, futures, locks, semaphore, event loop |
| Архитектура | Factory, Abstract Factory, Strategy, Decorator, Singleton, Repository, Unit of Work |
| Типизация и валидация | type hints, generics, `Typed`‑подходы, Pydantic v2 |
| Web и automation | FastAPI, Flask, CLI на `argparse` и `click`, HTTP‑запросы, scraping |
| Data | NumPy, Pandas, CSV, фильтрация, группировки, объединение таблиц и очистка данных |
| Algorithms | binary search, two pointers, prefix sums |
| Инфраструктура | PostgreSQL, SQLAlchemy, Alembic, Redis, RabbitMQ, Celery, Docker Compose |

## Карта проекта

### Учебные разделы

| Папка | Содержание |
| --- | --- |
| [`01_python_basics`](01_python_basics) | Первые программы, типы данных, арифметика, строки, срезы, распаковка и comprehensions. |
| [`02_data_structures_and_files`](02_data_structures_and_files) | Словари, множества, кортежи, файловый ввод‑вывод и обработка исключений. |
| [`03_advanced_python`](03_advanced_python) | Продвинутая практика: ООП, функциональный стиль, concurrency, паттерны проектирования, typing и утилиты. |
| [`04_web_db_automation`](04_web_db_automation) | Веб‑приложения на FastAPI/Flask, работа с PostgreSQL, CLI, HTTP API и web scraping. |
| [`05_exercises`](05_exercises) | Практические и основные задания для закрепления материала. |
| [`algorithms`](algorithms) | Примеры базовых алгоритмов поиска и обработки массивов. |
| [`numpy_practice`](numpy_practice) | Массивы NumPy, размерности, `axis`, reshape, dtype и математические операции. |
| [`pandas_practice`](pandas_practice) | Индексация, фильтрация, очистка, `groupby`, `merge`, `join`, `concat` и CSV‑датасеты. |

### Мини‑проекты и интеграции

| Папка | Что демонстрирует |
| --- | --- |
| [`async_db_example`](async_db_example) | Асинхронный FastAPI + SQLAlchemy + PostgreSQL: модели, DTO, repository, dependency injection, lifecycle и Alembic. |
| [`EventAnalyticsEngine`](EventAnalyticsEngine) | Асинхронный Repository/Unit of Work, пользователи и логи событий, связи SQLAlchemy и `selectinload`. Демонстрация работает на SQLite in-memory. |
| [`redis_example`](redis_example) | REST API пользователей поверх Redis: connection pool, hash, set для проверки email и последовательная генерация ID. |
| [`rabbitmq_example`](rabbitmq_example) | Producer/consumer на `aio-pika`: FastAPI отправляет задачу в очередь, consumer принимает её и запускает обработку. |
| [`celery_example`](celery_example) | FastAPI + Celery + RabbitMQ: отправка фоновой задачи, retry и получение `task_id`. |
| [`PDF_generator`](PDF_generator) | Архитектурный пример сервиса генерации файлов: REST, SQLAlchemy, Alembic, Celery, RabbitMQ, репозитории и сервисный слой. |

## Быстрый старт

Требуется Python `3.14.5+` согласно корневому `pyproject.toml`.

```bash
git clone <URL-репозитория>
cd 30-days-of-python

uv sync
source .venv/bin/activate
```

Если `uv` не установлен, можно создать окружение стандартными средствами Python:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install numpy pandas pandas-stubs
```

## Запуск отдельных примеров

Большинство учебных файлов запускается напрямую из корня проекта:

```bash
python 01_python_basics/hello_world.py
python 03_advanced_python/concurrency/semaphore_example.py
python algorithms/prefix_sums.py
python pandas_practice/groupby_basics.py
```

Для мини‑проектов установите зависимости из их каталога:

```bash
python -m pip install -r async_db_example/requirements.txt
python -m pip install -r redis_example/requirements.txt
```

Запуск FastAPI обычно выполняется из корня проекта:

```bash
uvicorn async_db_example.main:app --reload --port 8001
uvicorn redis_example.main:app --reload --port 8001
uvicorn rabbitmq_example.main:app --reload --port 8001
uvicorn PDF_generator.main:app --reload --port 8001
```

После запуска документация FastAPI доступна по адресу [`http://127.0.0.1:8001/docs`](http://127.0.0.1:8001/docs).

## Docker и внешние сервисы

Каталоги `async_db_example`, `celery_example`, `rabbitmq_example`, `redis_example` и `PDF_generator` содержат собственные `Dockerfile` и/или `docker-compose.yml`. Они рассчитаны на запуск соответствующей инфраструктуры: PostgreSQL, Redis, RabbitMQ и Celery.

Перед запуском проверьте переменные окружения в исходниках и compose‑файлах, например:

```bash
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/dbname
REDIS_URL=redis://localhost:6379/0
RABBITMQ_URL=amqp://guest:guest@localhost:5672/
```

Значения по умолчанию подходят только для локальной демонстрации. Не размещайте реальные пароли и токены в коде или Git.

## Важные замечания

- Это учебная коллекция, а не единое production‑приложение: у разных примеров свои зависимости и способы запуска.
- Некоторые файлы специально показывают концепцию и требуют доработки перед использованием в реальном сервисе.
- `event_loop.py` обращается к демонстрационным URL, поэтому сетевой запрос может завершиться ошибкой.
- `lazy_evaluation.py` ожидает файл `app.log` при выполнении соответствующего участка.
- Для примеров с PostgreSQL, Redis и RabbitMQ сначала запустите нужные сервисы и задайте корректные connection string.

## Идеи для следующего шага

1. Добавить единый `ruff`/`pytest` workflow для проверки всех разделов.
2. Вынести общие зависимости в понятные группы extras или отдельные файлы requirements.
3. Добавить тесты к мини‑проектам и единые команды запуска через `Makefile` или `Taskfile`.
4. Дополнить каждый мини‑проект небольшим API‑описанием и примерами запросов.

## Статус

Репозиторий развивается как практический журнал изучения Python и backend‑разработки. Новые примеры можно добавлять в соответствующий тематический каталог, сохраняя принцип: один файл или папка — одна понятная концепция.
