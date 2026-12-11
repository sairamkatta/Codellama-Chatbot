---
title: SaiCodes Code Assistant
emoji: 🐍
colorFrom: blue
colorTo: purple
sdk: gradio
sdk_version: 6.33.0
python_version: '3.12'
app_file: app.py
pinned: false
---

# SaiCodes Code Assistant

This Gradio Space runs the code assistant against an Ollama-compatible API
server. It cannot access Ollama running on your personal computer.

## Configure the model endpoint

In the Space **Settings**, add:

- `OLLAMA_BASE_URL` as a variable containing a reachable Ollama-compatible
  server URL.
- `OLLAMA_MODEL` as a variable containing the model name available on that server.
- `OLLAMA_API_KEY` as a secret if the server requires a bearer token.

Use the exact model identifier available on the configured server. The default is
`SaiCodes`; your locally downloaded model is not automatically copied to the Space.

## Build and test

The Space installs dependencies from `requirements.txt` and launches `app.py`.
After adding the files and configuring the endpoint, wait for the Space to build
and test a coding request in the app.
