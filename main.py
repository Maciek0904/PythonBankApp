from fastapi import FastAPI
from database import Base, engine

# Import models so SQLAlchemy registers them
from models.models import User, BankAccount, TransactionRecord

app = FastAPI(title="Python Bank API")


@app.on_event("startup")
def startup():
    print("Creating database tables (if not exist)...")
    Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"message": "Bank API is running!"}
