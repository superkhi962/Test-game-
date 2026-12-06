from fastapi import FastAPI

app = FastAPI(
    title="Aurex Backend",
    version="0.1"
)

@app.get("/")
def home():
    return {
        "name": "Aurex Backend",
        "status": "online",
        "model": "Aurex GPT Cloud v0.1",
        "model_connected": False
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.get("/model")
def model_status():
    return {
        "name": "Aurex GPT Cloud v0.1",
        "status": "not_loaded",
        "message": "The model has not been connected yet."
    }
