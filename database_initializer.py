from database import init_db

# Import all models here
from models.customer_model import Customer
from models.address_model import Address


if __name__ == "__main__":

    print("Creating tables...")

    init_db()

    print("All tables created successfully.")