from fastapi import FastAPI
from sqlalchemy import create_engine, text
import os
DATABASE_URL="postgresql://taskflow:taskflow@localhost:5432/taskflow"

app = FastAPI(title="TaskFlow API")

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/db-ping")
def db_ping():
    engine = create_engine(DATABASE_URL)
    with engine.connect() as conn:
        v = conn.execute(text("select 1")).scalar_one()
    return {"db_ok": v == 1}