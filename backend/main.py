from fastapi import FastAPI
from routes.health import router as health_router
from routes.chat import router as chat_router
from config import settings

app = FastAPI(
    title=settings.APP_NAME
)

app.include_router(health_router)
app.include_router(chat_router)