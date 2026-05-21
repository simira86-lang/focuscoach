from fastapi import FastAPI
from app.database import engine
from app import models
from app.routes import router

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Focus Coach API",
    description="Backend for Focus Coach — student monitoring for online school parents",
    version="1.0.0"
)

app.include_router(router)

@app.get("/")
def home():
    return {"message": "Focus Coach API is running ✅"}