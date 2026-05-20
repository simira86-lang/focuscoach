from fastapi import FastAPI
from app.routes import router

app = FastAPI(
    title="Focus Coach API",
    description="Backend for Focus Coach — student monitoring for online school parents",
    version="1.0.0"
)

app.include_router(router)

@app.get("/")
def home():
    return {"message": "Focus Coach API is running ✅"}