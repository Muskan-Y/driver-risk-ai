from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import upload, analyze, results

app = FastAPI(
    title="Driver Risk AI",
    description="POC for driver behavior and risk analysis",
    version="0.1.0"
)

# ✅ CORS CONFIGURATION
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload.router)
app.include_router(analyze.router)
app.include_router(results.router)

@app.get("/health")
def health_check():
    return {"status": "ok"}