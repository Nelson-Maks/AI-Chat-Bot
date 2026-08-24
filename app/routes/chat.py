from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.models.conversation import Conversation
from app.models.message import Message
from app.schemas.message import MessageCreate
from app.services.ai_service import stream_ai, generate_title


router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

def generate_response(messages, conversation, db):
    full_response = ""

    try:
        for chunk in stream_ai(messages):
            full_response += chunk
            yield chunk

        ai_message = Message(
            conversation_id=conversation.id,
            role="assistant",
            content=full_response
        )

        db.add(ai_message)
        db.commit()

    except Exception:
        db.rollback()
        yield "Sorry, I was unable to generate a response."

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

    user_message = Message(
        conversation_id=conversation.id,
        role="user",
        content=message.content
    )

    try:
        db.add(user_message)
        db.commit()

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Failed to save message."
        )

    return StreamingResponse(
        generate_response(
            messages,
            conversation,
            db
        ),
        media_type="text/plain"
    )