from fastapi import FastAPI

from app.routes.chat import router as chat_router

from app.routes.auth import router as auth_router

from app.database.database import Base, engine
from app.models import User
from app.routes.conversation import router as conversation_router
from app.routes.user import router as user_router
from app.routes import payments

app = FastAPI()

app.include_router(chat_router)
app.include_router(auth_router)
app.include_router(user_router)
app.include_router(payments.router)
app.include_router(conversation_router)

Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {
        "message": "AI Chat Backend Running 🚀"
    }


app.include_router(chat_router)