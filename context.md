# Grigori Stack Context

## Modules and Services
- `services/video-composer`: placeholder API for composing video using ffmpeg (implementation TBD).
- `services/tts-service`: optional local TTS service (implementation TBD).
- `n8n`: workflow automation with data stored under `data/n8n`.
- `comfyui`: configuration and workflows stored under `data/comfyui`.
- `ollama`: LLM models stored under `data/ollama`.

## Data Layout
- Shared media, audio, and metadata stored in `data/shared-media` and reused by services.
- TTS cache/configuration stored in `data/tts`.
- Workflow exports stored in `n8n-workflows/` (e.g., `grigori-short.json`).

## Conventions
- Docker Compose orchestrates services; environment variables come from `.env`.
- New Flyway migrations (if added) should follow `V0XX__name.sql` numbering.
- Use Lombok, Hibernate, and JPA for Java components if introduced in future work.

## Endpoints and Workers
- Application endpoints and workers are not yet implemented; add details here when services gain routes or background jobs.
