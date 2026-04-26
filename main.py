from fastapi import FastAPI
from datetime import datetime

app = FastAPI()

@app.get("/")
def read_root():
    return {
        "status": "active",
        "agent": "Test Agent 01",
        "message": "Hello from Hetzner Coolify!",
        "timestamp": datetime.now()
    }
