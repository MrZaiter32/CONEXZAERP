from fastapi import FastAPI

app = FastAPI(title="CONEXZAERP Identity Service")


@app.get("/", tags=["meta"])
def root():
    return {"service": "identity", "status": "ok"}


@app.get("/health", tags=["health"])
def health():
    return {"status": "ok"}

