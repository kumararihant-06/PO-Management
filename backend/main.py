from fastapi import FastAPI
from database import engine, Base
import models 

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title= "PO Management System",
    description="Purchase Order Management API - IV Innovations.",
    version="1.0.0"
)

@app.get("/")
def hello():
    return {"message": "PO management API running"}
