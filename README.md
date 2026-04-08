# Контрольная работа №3 (FastAPI)

В репозитории реализованы задания:
- 6.1
- 6.2
- 6.3
- 6.4 + 6.5 (объединено, так как 6.5 расширяет 6.4)
- 7.1
- 8.1
- 8.2

## Установка

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Переменные окружения

Скопируйте пример:

```bash
cp .env.example .env
```

`.env` не должен попадать в git.

## Запуск приложений

Каждое задание запускается отдельно:

```bash
uvicorn app.task_6_1:app --reload
uvicorn app.task_6_2:app --reload
uvicorn app.task_6_3:app --reload
uvicorn app.task_6_4_6_5:app --reload
uvicorn app.task_7_1:app --reload
uvicorn app.task_8_1:app --reload
uvicorn app.task_8_2:app --reload
```

## Быстрое тестирование curl

### 6.1

```bash
curl -i -u admin:12345 http://127.0.0.1:8000/login
curl -i -u admin:wrong http://127.0.0.1:8000/login
```

### 6.2

```bash
curl -i -X POST http://127.0.0.1:8000/register -H "Content-Type: application/json" -d '{"username":"user1","password":"correctpass"}'
curl -i -u user1:correctpass http://127.0.0.1:8000/login
curl -i -u user1:wrongpass http://127.0.0.1:8000/login
```

### 6.3

DEV:

```bash
MODE=DEV DOCS_USER=docs DOCS_PASSWORD=docs uvicorn app.task_6_3:app --reload
curl -i -u docs:docs http://127.0.0.1:8000/docs
```

PROD:

```bash
MODE=PROD uvicorn app.task_6_3:app --reload
curl -i http://127.0.0.1:8000/docs
```

### 6.4 + 6.5

```bash
curl -i -X POST http://127.0.0.1:8000/register -H "Content-Type: application/json" -d '{"username":"alice","password":"qwerty123"}'
curl -i -X POST http://127.0.0.1:8000/login -H "Content-Type: application/json" -d '{"username":"alice","password":"qwerty123"}'
```

Подставьте токен в запрос:

```bash
curl -i http://127.0.0.1:8000/protected_resource -H "Authorization: Bearer <TOKEN>"
```

### 7.1

```bash
curl -i -X POST http://127.0.0.1:8000/login -H "Content-Type: application/json" -d '{"username":"john","role":"user"}'
```

С токеном:

```bash
curl -i http://127.0.0.1:8000/protected_resource -H "Authorization: Bearer <TOKEN>"
curl -i http://127.0.0.1:8000/resources -H "Authorization: Bearer <TOKEN>"
```

### 8.1

```bash
curl -i -X POST http://127.0.0.1:8000/register -H "Content-Type: application/json" -d '{"username":"test_user","password":"12345"}'
```

### 8.2

```bash
curl -i -X POST http://127.0.0.1:8000/todos -H "Content-Type: application/json" -d '{"title":"Buy groceries","description":"Milk, eggs, bread"}'
curl -i http://127.0.0.1:8000/todos/1
curl -i -X PUT http://127.0.0.1:8000/todos/1 -H "Content-Type: application/json" -d '{"title":"Buy groceries","description":"Milk, eggs, bread","completed":true}'
curl -i -X DELETE http://127.0.0.1:8000/todos/1
```
