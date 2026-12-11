---
title: SaiCodes Code Assistant
emoji: "\U0001F40D"
colorFrom: blue
colorTo: purple
sdk: docker
app_port: 8501
---

# Assignment 39: SaiCodes GenAI App Deployment

This project deploys a Streamlit coding assistant to Streamlit Community Cloud
and Hugging Face Spaces. It supports generating, explaining, debugging, and
optimizing code with an Ollama-compatible model endpoint.

## Important: cloud model connection

The app's default endpoint, `http://localhost:11434`, is for local development.
In a cloud deployment, `localhost` refers to the app container, not your
computer. For Ollama Cloud, set `OLLAMA_BASE_URL` to `https://ollama.com`,
choose an available model from the [Ollama Cloud model list](https://ollama.com/search?c=cloud),
and set `OLLAMA_API_KEY`. The local default `SaiCodes` will only work if that
exact model exists in your Ollama Cloud account. For another Ollama-compatible
server, use its publicly reachable HTTPS base URL and a model available there.

The app sends requests to `<OLLAMA_BASE_URL>/api/generate`. It does not host
Ollama or download a model in the Streamlit container. `HF_TOKEN` is not used by
this app; do not add it unless you later integrate a Hugging Face API.

## Run locally

1. Install Python 3.10 or later and Ollama.
2. Verify that your downloaded SaiCodes model is available:

   ```powershell
   ollama list
   ollama run SaiCodes
   ```

3. Install dependencies and start the app:

   ```powershell
   python -m pip install -r requirements.txt
   streamlit run app.py
   ```

The default local settings are `OLLAMA_BASE_URL=http://localhost:11434` and
`OLLAMA_MODEL=SaiCodes`. Check `ollama list` and use the exact model name shown
there if your local model has a different name or tag. The app expects the
model to already be downloaded; it does not pull models automatically.

Override settings with environment variables or `.streamlit/secrets.toml` (keep
that file out of Git).

## Deploy on Streamlit Community Cloud

1. Push this project to a GitHub repository. Include `app.py`,
   `requirements.txt`, and this `README.md`.
2. In [Streamlit Community Cloud](https://share.streamlit.io/), choose **Create
   app**, select the GitHub repository, branch, and `app.py`, then deploy.
3. In the app's **Advanced settings** or **Settings → Secrets**, add the
   following TOML, replacing the example values:

   ```toml
   OLLAMA_BASE_URL = "https://ollama.com"
   OLLAMA_MODEL = "your-available-cloud-model"
   OLLAMA_API_KEY = "set-your-key-here"
   ```

   Omit `OLLAMA_API_KEY` if the endpoint does not require authentication.
4. Open the deployed app URL and test a short prompt. A successful page load
   alone does not confirm that the model endpoint is reachable.

## Deploy on Hugging Face Spaces

The project root includes a Dockerfile for a Space using the repository root.
There is also a self-contained upload bundle in `huggingface-space/`.

1. Create a new [Hugging Face Space](https://huggingface.co/new-space) and
   select **Docker** as its SDK.
2. Either connect/upload the project root, or upload the *contents* of
   `huggingface-space/` to the Space repository root. The selected repository
   root must contain `README.md`, `Dockerfile`, `app.py`, and `requirements.txt`.
3. In **Settings**, add `OLLAMA_BASE_URL=https://ollama.com` and the selected
   `OLLAMA_MODEL` as Space variables. Add `OLLAMA_API_KEY` as a Space secret.
4. Wait for the Space to build, open its app URL, and submit a short test prompt.

Check Hugging Face's current Space hardware, availability, and pricing when
creating the Space. The app needs outbound network access to the configured
Ollama endpoint.

## Configuration

| Name | Required for cloud | Description |
| --- | --- | --- |
| `OLLAMA_BASE_URL` | Yes | Reachable base URL for the Ollama-compatible API; use `https://ollama.com` for Ollama Cloud |
| `OLLAMA_MODEL` | Yes | Model identifier available to your Ollama Cloud account or server |
| `OLLAMA_API_KEY` | Yes for Ollama Cloud | Bearer token for the API; keep it in host Secrets |

Never commit `.env`, API keys, or `.streamlit/secrets.toml`. Configure credentials
in each hosting platform's secret settings instead.

## Platform comparison

| Platform | Advantages | Trade-offs | Good fit |
| --- | --- | --- | --- |
| Streamlit Community Cloud | Direct GitHub deployment; straightforward for Streamlit apps | Requires GitHub access; app resources and availability depend on the platform; external model endpoint is still needed | Fast demos and small Streamlit projects |
| Hugging Face Spaces | Built for ML demos; Docker SDK supports custom runtime setup; Space URLs are easy to share | Docker build/runtime and hardware configuration add steps; quotas and pricing depend on current account/hardware options | ML demos and projects already using the Hugging Face ecosystem |

Both platforms host the interface; neither makes the app's local Ollama server
available in the cloud. The app needs a separate reachable inference endpoint.

## Project files

- `app.py` — Streamlit interface and Ollama-compatible API client
- `requirements.txt` — Python dependencies
- `Dockerfile` — Hugging Face Docker Space runtime
- `huggingface-space/` — self-contained Docker Space upload bundle
- `CodeLlama_Assignment.ipynb` — assignment notebook