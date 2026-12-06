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
        "model": "Aurex GPT Cloud v0.1"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
