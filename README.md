[![API tests](https://github.com/pav1top/Autotests-on-Python/actions/workflows/tests.yml/badge.svg)](https://github.com/pav1top/Autotests-on-Python/actions/workflows/tests.yml)

# Autotests on Python

API-автотесты для [jsonplaceholder](https://jsonplaceholder.typicode.com) на pytest + requests.
Проект построен по слоистой архитектуре: тесты не знают про HTTP напрямую — они работают с клиентами,
а ответы проверяются на контракт через Pydantic-схемы.

## Стек

- Python, pytest, requests
- Pydantic v2 — валидация контрактов ответов (`extra="forbid"`, кастомные валидаторы)
- Faker — генерация тестовых данных
- allure-pytest — отчёты и пошаговая разметка
- ruff — линтинг
- GitHub Actions — CI: линт, тесты, публикация Allure-отчёта на GitHub Pages

## Структура проекта

```
.
├── src/
│   ├── config.py                 # BASE_URL и DEFAULT_TIMEOUT из переменных окружения
│   ├── clients/
│   │   ├── base_client.py        # BaseClient поверх requests.Session + Allure-вложения
│   │   ├── posts_client.py       # методы /posts
│   │   └── users_client.py       # методы /users
│   └── schemas/
│       ├── post.py               # Post, PostList
│       └── user.py               # User, Address, Geo, Company, UserList
├── tests/
│   ├── conftest.py               # фикстуры клиентов и post_payload (Faker)
│   ├── test_posts.py
│   └── test_users.py
├── pytest.ini
├── requirements.txt
└── .github/workflows/tests.yml
```

## Что покрыто

| Метод | Эндпоинт | Что проверяется |
|---|---|---|
| GET | `/posts` | 200, список из 100 постов валиден по схеме `PostList` |
| GET | `/posts?userId=1` | 200, все посты принадлежат пользователю 1 |
| GET | `/posts/{id}` | 200, `id` совпадает с запрошенным, ответ валиден по `Post` |
| GET | `/posts/{id}` (невалидные `-1, 0, 101, 99999, abc`) | 404, тело `{}` |
| POST | `/posts` | 201, поля совпадают с отправленными, ответ валиден по `Post` |
| PUT | `/posts/1` | 200, полная замена поста, ответ валиден по `Post` |
| PATCH | `/posts/1` | 200, частичное обновление, остальные поля не затронуты |
| DELETE | `/posts/1` | 200, тело `{}` |
| GET | `/users` | 200, список из 10 пользователей валиден по `UserList` |
| GET | `/users/{id}` | 200, пользователь валиден по `User`, `id` совпадает |
| GET | `/users/{id}` (несуществующие `11, 99999, -1`) | 404, тело `{}` |
| GET | `/users/1/posts` | 200, все посты принадлежат пользователю 1 |

## Запуск

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest
```

Полезные команды:

```
pytest -m smoke                 # только smoke-тесты
pytest -m positive              # только позитивные
pytest -m negative              # только негативные
ruff check .                    # линтинг
allure serve allure-results     # смотреть Allure-отчёт локально
```

Переменные окружения (необязательно): `BASE_URL`, `DEFAULT_TIMEOUT`.

## Allure Report

После каждого пуша в `main` отчёт собирается в CI и публикуется на GitHub Pages:
**https://pav1top.github.io/Autotests-on-Python/**
