import requests
from sqlalchemy.orm import Session
from models.customer import Customer

FLASK_URL = "http://mock-server:5000/api/customers"

def get_all_customers():
    
    limit = 10
    customers = []
    page = 1

    while True:
        result = requests.get(f"{FLASK_URL}?page={page}&limit={limit}")
        data = result.json()

        customers.extend(data["data"])
        if len(data["data"]) < limit:
            break

        page += 1

    return customers


def upsert_customers(db: Session, customers):
    count = 0

    for customer in customers:
        existing = db.query(Customer).filter_by(customer_id=customer["customer_id"]).first()
        if existing:
            for key, value in customer.items():
                setattr(existing, key, value)
                
        else:
            db.add(Customer(**customer))
            
        count += 1

    db.commit()
    return count
