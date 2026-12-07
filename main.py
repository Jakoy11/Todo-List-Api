
from fastapi import FastAPI

from database import Base, engine
import models

from routers import auth, todos

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Todo List API",
    description="REST API untuk mengelola daftar tugas",
    version="1.0.0"
)

app.include_router(auth.router)
app.include_router(todos.router)


@app.get("/")
def home():
    return {"message": "Todo List API is running"}
