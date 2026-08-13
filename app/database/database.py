from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker


DATABASE_URL = (
    "postgresql://postgres:maks1231@localhost:5432/Ai_Chat_Bot"
)

engine = create_engine(DATABASE_URL)

sessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

def get_db():
    db = sessionLocal()

    try:
        yield db
    finally:
        db.close()

from app.models.user import User
from app.models.conversation import Conversation
from app.models.message import Message

Base.metadata.create_all(bind=engine)