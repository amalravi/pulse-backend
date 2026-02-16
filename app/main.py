from fastapi import FastAPI

app = FastAPI(title="Pulse API", version="2.0.0")

@app.get("/health")
def health_check():
    return {"status": "ok"}