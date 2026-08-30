from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

from app.config.settings import settings


DATABASE_URL = settings.database_url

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
from app.models.usage import Usage

Base.metadata.create_all(bind=engine)