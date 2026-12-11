# Assignment 39: SaiCodes GenAI App Deployment

This project includes a local Streamlit coding assistant and UI-only deployments
for Streamlit Community Cloud and Hugging Face Spaces. The local app supports
generating, explaining, debugging, and optimizing code with Ollama.

## Local-only inference and privacy

The app sends prompts only to Ollama on the same machine. Non-local Ollama
endpoints are blocked in both interfaces. In Streamlit Cloud and Hugging Face
Spaces, `localhost` refers to the hosted container, not your computer, so the
hosted apps provide the interface but cannot use your locally downloaded
SaiCodes model. Run the Streamlit app locally to get model responses. No remote
model endpoint or API key is used.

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
3. Open the deployed app URL. The hosted interface explains that local Ollama
   is unavailable there; prompts are not sent to a remote model.

## Deploy on Hugging Face Spaces

The Hugging Face Space uses the Gradio app in `huggingface-space/`. This matches
the Space's ZeroGPU hardware; ZeroGPU does not support the Docker/Streamlit SDK.

1. Create a new [Hugging Face Space](https://huggingface.co/new-space) and
   select **Gradio** as its SDK, or update the existing Space to use Gradio.
2. Upload or push the *contents* of `huggingface-space/` to the Space repository
   root. It contains the Gradio metadata, `app.py`, and `requirements.txt`.
3. Wait for the Space to build and open its app URL. The interface explains
   that local Ollama is unavailable in the hosted container; prompts are not
   sent to a remote model.

## Configuration

| Name | Required for cloud | Description |
| --- | --- | --- |
| `OLLAMA_BASE_URL` | No | Local Ollama URL; only loopback hosts are allowed |
| `OLLAMA_MODEL` | No | Local model identifier; defaults to `SaiCodes` |

Never commit `.env`, API keys, or `.streamlit/secrets.toml`. Configure credentials
in each hosting platform's secret settings only if adding a remote inference
integration in the future.

## Platform comparison

| Platform | Advantages | Trade-offs | Good fit |
| --- | --- | --- | --- |
| Streamlit Community Cloud | Direct GitHub deployment; straightforward for Streamlit apps | Hosted interface cannot use Ollama installed on your computer | Demos where a UI-only cloud deployment is sufficient |
| Hugging Face Spaces | Built for ML demos; Gradio Spaces support the current ZeroGPU configuration | Hosted interface cannot use Ollama installed on your computer | Demos where a UI-only cloud deployment is sufficient |

Both platforms host the interface; neither makes the app's local Ollama server
available in the cloud. This project intentionally blocks remote inference.

## Project files

- `app.py` — Streamlit interface and Ollama-compatible API client
- `requirements.txt` — Python dependencies
- `Dockerfile` — optional Docker runtime for the Streamlit app
- `huggingface-space/` — self-contained Gradio Space upload bundle
- `CodeLlama_Assignment.ipynb` — assignment notebook