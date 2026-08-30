from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse

from sqlalchemy.orm import Session

from app.database.database import get_db
from app.dependencies import get_current_user

from app.models.user import User
from app.models.conversation import Conversation
from app.models.message import Message
from app.models.usage import Usage

from app.schemas.message import MessageCreate

from app.services.ai_service import stream_ai
from app.services.usage_service import track_message_usage
from app.services.plan_service import has_reached_message_limit

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

def generate_response(messages, conversation, db, user_id):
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

        track_message_usage(
            db,
            user_id
        )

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

    usage = db.query(Usage).filter(
        Usage.user_id == current_user.id
    ).order_by(
        Usage.month.desc()
    ).first()

    messages_used = usage.messages_used if usage else 0

    if has_reached_message_limit(messages_used, current_user.plan):
        raise HTTPException(
            status_code=403,
            detail="Monthly message limit reached. Please upgrade your plan to continue."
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
            db,
            current_user.id
        ),
        media_type="text/plain"
    )