import re

from database import get_db_session
from models.customer_model import Customer


def validate_required_fields(*fields):

    for field in fields:

        if field is None:
            return False

        if str(field).strip() == "":
            return False

    return True


def validate_email(customer_email):

    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

    return bool(re.match(pattern, customer_email))


def validate_phone(customer_phone):

    pattern = r"^[6-9]\d{9}$"

    return bool(re.match(pattern, customer_phone))


def check_duplicate_email(customer_email):

    with get_db_session() as session:

        existing_customer = (
            session.query(Customer)
            .filter(Customer.email == customer_email)
            .first()
        )

        if existing_customer:
            return True

    return False