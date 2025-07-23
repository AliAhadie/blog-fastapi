from fastapi import FastAPI
from database import engine, Base
import models

app=FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello World"}

Base.metadata.create_all(bind=engine)