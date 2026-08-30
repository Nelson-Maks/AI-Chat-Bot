from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.database.database import Base


class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    username = Column(String, nullable=False)

    email = Column(String, unique=True, nullable=False)

    password = Column(String, nullable=False)

    plan = Column(
        String,
        nullable=False,
        default="free"
    )

    conversations = relationship(
        "Conversation",
        back_populates="user",
        cascade="all, delete"
    )

    usage = relationship(
        "Usage",
        back_populates="user",
        cascade="all, delete"
    )