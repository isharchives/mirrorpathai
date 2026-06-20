from fastapi import FastAPI
from app.db.database import engine
from app.db.base import Base

from app.models.user import User

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Backend Running"}