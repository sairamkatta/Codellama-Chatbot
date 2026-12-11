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

This Gradio Space hosts the assistant interface. It cannot access Ollama running
on your personal computer.

## Local-only behavior

The app allows requests only to a loopback Ollama server. In a hosted Space,
`localhost` refers to the Space container, not your computer, so this interface
cannot use a model downloaded on your PC. Prompts are not sent to remote
endpoints. Run the Streamlit app locally with Ollama for model responses.

## Build and test

The Space installs dependencies from `requirements.txt` and launches `app.py`.
After the build finishes, open the app to use its interface. Requests will show
the local-only explanation if the Space cannot reach a local Ollama server.
