import httpx

from app.config import settings


PAYSTACK_BASE_URL = "https://api.paystack.co"


def initialize_transaction(
    email: str,
    amount: int
):
    response = httpx.post(
        f"{PAYSTACK_BASE_URL}/transaction/initialize",
        headers={
            "Authorization": f"Bearer {settings.paystack_secret_key}",
            "Content-Type": "application/json"
        },
        json={
            "email": email,
            "amount": amount
        }
    )

    response.raise_for_status()

    return response.json()