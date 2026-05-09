from fastapi import FastAPI
from app.database import engine
from app import models   # 👈 IMPORTANT (must come before create_all)
from app.routers import user

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(user.router)


@app.get("/")
def home():
    return {"message": "Fitness Booking API Running"}