# Grigori Stack

This repository scaffolds a containerized stack for media automation. Components include:

- **video-composer**: API for composing videos with ffmpeg (to be implemented).
- **tts-service**: Optional local TTS service.
- **n8n**: Workflow automation with persistent data in `data/n8n`.
- **comfyui**: Configuration/workflows stored in `data/comfyui`.
- **ollama**: Local LLM models under `data/ollama`.

Shared media and metadata live in `data/shared-media` and are mounted into relevant containers. Workflow exports should be placed in `n8n-workflows/`.

Use `docker-compose.yml` to start the stack after filling required values in `.env`.
