from fastapi import FastAPI

app = FastAPI(title="TTS Service")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/synthesize")
def synthesize() -> dict[str, str]:
    # Placeholder implementation for text-to-speech synthesis
    return {"message": "synthesis pending implementation"}
