from datetime import datetime, timedelta, timezone
import os

import jwt
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel


JWT_SECRET = os.getenv("JWT_SECRET", "super-secret-key")
JWT_ALGORITHM = "HS256"
JWT_EXP_MINUTES = int(os.getenv("JWT_EXP_MINUTES", "30"))

app = FastAPI(title="KR3 Task 7.1")
bearer = HTTPBearer(auto_error=False)

ROLE_PERMISSIONS = {
    "admin": {"create", "read", "update", "delete"},
    "user": {"read", "update"},
    "guest": {"read"},
}


class LoginPayload(BaseModel):
    username: str
    role: str


def create_access_token(username: str, role: str) -> str:
    now = datetime.now(timezone.utc)
    payload = {
        "sub": username,
        "role": role,
        "iat": int(now.timestamp()),
        "exp": int((now + timedelta(minutes=JWT_EXP_MINUTES)).timestamp()),
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)


def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(bearer)) -> dict:
    if credentials is None or credentials.scheme.lower() != "bearer":
        raise HTTPException(status_code=401, detail="Missing or invalid token")
    try:
        payload = jwt.decode(credentials.credentials, JWT_SECRET, algorithms=[JWT_ALGORITHM])
    except jwt.PyJWTError as exc:
        raise HTTPException(status_code=401, detail="Invalid token") from exc
    role = payload.get("role")
    username = payload.get("sub")
    if role not in ROLE_PERMISSIONS or not isinstance(username, str):
        raise HTTPException(status_code=401, detail="Invalid token payload")
    return {"username": username, "role": role}


def require_role(*allowed_roles: str):
    def checker(user: dict = Depends(get_current_user)):
        if user["role"] not in allowed_roles:
            raise HTTPException(status_code=403, detail="Forbidden")
        return user

    return checker


@app.post("/login")
def login(payload: LoginPayload):
    if payload.role not in ROLE_PERMISSIONS:
        raise HTTPException(status_code=400, detail="Unknown role")
    token = create_access_token(payload.username, payload.role)
    return {"access_token": token, "token_type": "bearer", "role": payload.role}


@app.get("/protected_resource")
def protected_resource(user: dict = Depends(require_role("admin", "user"))):
    return {"message": "Access granted", "user": user["username"], "role": user["role"]}


@app.post("/resources")
def create_resource(user: dict = Depends(require_role("admin"))):
    return {"message": "Resource created", "by": user["username"]}


@app.get("/resources")
def read_resource(user: dict = Depends(require_role("admin", "user", "guest"))):
    return {"message": "Resource read", "by": user["username"]}


@app.put("/resources")
def update_resource(user: dict = Depends(require_role("admin", "user"))):
    return {"message": "Resource updated", "by": user["username"]}


@app.delete("/resources")
def delete_resource(user: dict = Depends(require_role("admin"))):
    return {"message": "Resource deleted", "by": user["username"]}
