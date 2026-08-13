from backend.app.schemas import conversation
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.models.conversation import Conversation
from app.models.message import Message
from app.schemas.message import MessageCreate
from app.services.ai_service import ask_ai

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


@router.post("/")
def chat(
    message: MessageCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    conversation = db.query(Conversation).filter(
        Conversation.id == message.conversation_id,
        Conversation.user_id == current_user.id
    ).first()

    if not conversation:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found."
        )

    previous_messages = db.query(Message).filter(
        Message.conversation_id == conversation.id
    ).order_by(Message.created_at).all()

    messages = []

    for msg in previous_messages:
        messages.append({
            "role": msg.role,
            "content": msg.content
        })

    messages.append({
        "role": "user",
        "content": message.content
    })

    ai_response = ask_ai(messages)

    user_message = Message(
        conversation_id=conversation.id,
        role="user",
        content=message.content
    )

    ai_message = Message(
        conversation_id=conversation.id,
        role="assistant",
        content=ai_response
    )

    try:
        db.add(user_message)
        db.add(ai_message)
        db.commit()

    except Exception:
        db.rollback()
        raise HTTPException(
        status_code=500,
        detail="Failed to save message."
    )

    return {
    "conversation_id": conversation.id,
    "response": ai_response
    }
