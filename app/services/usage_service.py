from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models.usage import Usage


def track_message_usage(
    db: Session,
    user_id: int
):
    current_month = datetime.now(timezone.utc).replace(
        day=1,
        hour=0,
        minute=0,
        second=0,
        microsecond=0
    )

    usage = db.query(Usage).filter(
        Usage.user_id == user_id,
        Usage.month == current_month
    ).first()

    if not usage:
        usage = Usage(
            user_id=user_id,
            messages_used=1,
            month=current_month
        )

        db.add(usage)

    else:
        usage.messages_used += 1

    db.commit()

    return usage