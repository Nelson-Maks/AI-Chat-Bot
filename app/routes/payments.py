from fastapi import APIRouter, Depends, HTTPException

from app.models.user import User
from app.dependencies import get_current_user

from app.services.paystack_service import initialize_transaction
from app.services.plan_service import PRO_PRICE


router = APIRouter(
    prefix="/payments",
    tags=["Payments"]
)


@router.post("/initialize")
def initialize_payment(
    current_user: User = Depends(get_current_user)
):
    if current_user.plan == "pro":
        raise HTTPException(
            status_code=400,
            detail="You are already on the Pro plan."
        )

    try:
        payment = initialize_transaction(
            email=current_user.email,
            amount=PRO_PRICE
        )

        return {
            "authorization_url": payment["data"]["authorization_url"],
            "access_code": payment["data"]["access_code"],
            "reference": payment["data"]["reference"]
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to initialize payment."
        )