from fastapi import FastAPI
from app.database import engine,Base
from app import models
from app.routes.users import router as users_router
from app.routes.files import router as file_router

# Base.metadata.create_all(bind=engine)
app = FastAPI(
    title="AWS Highly Available Application",
    description="Python FastAPI Backend",
    version="1.0.0"
)
app.include_router(users_router)
app.include_router(file_router)
@app.get("/")
def home():
    return {
        "message": "AWS Application Running",
        "status": "success"
    }

@app.get("/health")
def health():
    return{
        "status": "healthy"
    }