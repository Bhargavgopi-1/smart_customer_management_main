from fastapi import FastAPI

app = FastAPI(
    title="Smart Customer Management API",
    description="FastAPI endpoints for Customer Management System",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Smart Customer Management API Running"
    }