from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI(title="FastAPI on Azure with Docker")

# Instrument /metrics for Prometheus
Instrumentator().instrument(app).expose(app)

@app.get("/")
def root():
    return {"message": "Hello from FastAPI on Azure!"}

@app.get("/healthz")
def health():
    return {"status": "ok"}
