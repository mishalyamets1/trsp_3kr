import os
import secrets

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.openapi.utils import get_openapi
from fastapi.responses import JSONResponse
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    MODE: str = "DEV"
    DOCS_USER: str = "docs"
    DOCS_PASSWORD: str = "docs"


settings = Settings()
mode = settings.MODE.upper()
if mode not in {"DEV", "PROD"}:
    raise RuntimeError("MODE must be DEV or PROD")

app = FastAPI(
    title="KR3 Task 6.3",
    docs_url=None,
    redoc_url=None,
    openapi_url=None,
)
security = HTTPBasic()


def docs_auth(credentials: HTTPBasicCredentials = Depends(security)) -> None:
    username_ok = secrets.compare_digest(credentials.username, settings.DOCS_USER)
    password_ok = secrets.compare_digest(credentials.password, settings.DOCS_PASSWORD)
    if not (username_ok and password_ok):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized",
            headers={"WWW-Authenticate": "Basic"},
        )


@app.get("/health")
def health():
    return {"status": "ok", "mode": mode}


if mode == "DEV":

    @app.get("/docs", include_in_schema=False, dependencies=[Depends(docs_auth)])
    def custom_swagger_ui_html():
        return get_swagger_ui_html(openapi_url="/openapi.json", title=f"{app.title} - Docs")

    @app.get("/openapi.json", include_in_schema=False, dependencies=[Depends(docs_auth)])
    def openapi():
        return JSONResponse(
            get_openapi(
                title=app.title,
                version="1.0.0",
                routes=app.routes,
            )
        )

else:
    # In PROD documentation routes stay absent and return 404 automatically.
    pass
