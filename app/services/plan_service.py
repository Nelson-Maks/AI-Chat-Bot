FREE_MESSAGE_LIMIT = 100
PRO_MESSAGE_LIMIT = 1000

PRO_PRICE = 500000  # ₦5,000 in kobo

def get_message_limit(plan: str):
    if plan == "pro":
        return PRO_MESSAGE_LIMIT

    return FREE_MESSAGE_LIMIT


def has_reached_message_limit(
    messages_used: int,
    plan: str
):
    return messages_used >= get_message_limit(plan)