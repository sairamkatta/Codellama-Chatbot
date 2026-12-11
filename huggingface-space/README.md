---
title: SaiCodes Code Assistant
emoji: 🐍
colorFrom: blue
colorTo: purple
sdk: docker
app_port: 8501
---

# SaiCodes Code Assistant

This Docker Space runs the Streamlit app with a locally accessible Ollama-compatible
API server. The Space cannot access Ollama running on your personal computer.

## Configure the model endpoint

In the Space **Settings**, add:

- `OLLAMA_BASE_URL` as a variable containing a reachable Ollama-compatible
  server URL.
- `OLLAMA_MODEL` as a variable containing the model name available on that server.
- `OLLAMA_API_KEY` as a secret if the server requires a bearer token.

Use the exact model identifier available on the configured server. The default is
`SaiCodes`; your locally downloaded model is not automatically copied to the Space.

## Build and test

The Space runs `app.py` with the included `Dockerfile` and `requirements.txt`.
After adding the files and configuring the endpoint, wait for the Docker build to
finish and test a coding request in the app.
