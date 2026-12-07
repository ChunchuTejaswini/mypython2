
from fastapi import FastAPI
from datetime import datetime

app = FastAPI(title="Hospital Management API")

@app.get("/")
def home():
    return {
        "message": "Hospital Management API is running!",
        "status": "Success"
    }

@app.get("/patients")
def get_patients():
    return {
        "patients": [
            {"id": 1, "name": "John", "age": 30},
            {"id": 2, "name": "David", "age": 45},
            {"id": 3, "name": "Sarah", "age": 28}
        ],
        "timestamp": datetime.now().isoformat()
    }