from fastapi import FastAPI
from api.routes_live import router as live_router

app = FastAPI(title="Smart Shunt API")

app.include_router(live_router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"message": "Smart Shunt System is running"}
