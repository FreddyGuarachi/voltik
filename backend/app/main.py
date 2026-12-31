from fastapi import FastAPI

from app.core.database import Base, engine
from app.products import models

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def home():
    return {"message": "voltik is running"}
