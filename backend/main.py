from fastapi import FastAPI
from app.api import upload, analyze

app = FastAPI(
    title="Driver Risk AI",
    description="POC for driver behavior and risk analysis",
    version="0.1.0"
)

app.include_router(upload.router)
app.include_router(analyze.router)

@app.get("/health")
def health_check():
    return {"status": "ok"}