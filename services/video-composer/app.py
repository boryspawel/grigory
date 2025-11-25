from fastapi import FastAPI

app = FastAPI(title="Video Composer")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/compose")
def compose_video() -> dict[str, str]:
    # Placeholder implementation for ffmpeg-based composition
    return {"message": "composition pending implementation"}
