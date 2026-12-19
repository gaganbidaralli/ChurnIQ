from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os
from pathlib import Path

# Load .env explicitly from backend directory before importing modules that read env vars
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)

from database.db import Base, engine
from api import predict, history, batch, analytics, report, clear, auth

app = FastAPI(title="Customer Churn API")

Base.metadata.create_all(bind=engine)

default_origins = [
    "https://customer-churn-app-one.vercel.app",
]
env_origins = [
    origin.strip().rstrip("/")
    for origin in os.getenv("FRONTEND_URL", "").split(",")
    if origin.strip()
]
allow_origins = list(dict.fromkeys(default_origins + env_origins))

app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"^http://(localhost|127\.0\.0\.1)(:\d+)?$",
    allow_origins=allow_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(predict.router)
app.include_router(history.router)
app.include_router(batch.router)
app.include_router(analytics.router)
app.include_router(report.router)
app.include_router(clear.router)
app.include_router(auth.router)

@app.get("/")
def root():
    return {"message": "Churn API running"}
