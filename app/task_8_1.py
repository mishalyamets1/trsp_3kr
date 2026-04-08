from fastapi import FastAPI
from pydantic import BaseModel

from app.task_8_1_database import get_db_connection, init_db

app = FastAPI(title="KR3 Task 8.1")
init_db()


class User(BaseModel):
    username: str
    password: str


@app.on_event("startup")
def startup() -> None:
    init_db()


@app.post("/register")
def register(user: User):
    conn = get_db_connection()
    try:
        conn.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (user.username, user.password),
        )
        conn.commit()
    finally:
        conn.close()
    return {"message": "User registered successfully!"}
