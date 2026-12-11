import json
import os
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

import gradio as gr
import spaces


MODEL_NAME = os.getenv("OLLAMA_MODEL", "SaiCodes")
OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL", "http://localhost:11434"
).rstrip("/")
LOCAL_OLLAMA_HOSTS = {"localhost", "127.0.0.1", "::1"}

TASK_INSTRUCTIONS = {
    "Generate Code": (
        "Write clear, correct Python code for the user's request. "
        "Include a short explanation and any important usage notes."
    ),
    "Explain Code": (
        "Explain what the supplied code does. Describe the key steps and "
        "include a small example when it helps."
    ),
    "Debug Code": (
        "Find the likely error in the supplied code, explain the cause, and "
        "provide a corrected version."
    ),
    "Optimize Code": (
        "Suggest practical improvements to the supplied code. Provide an "
        "improved version and briefly explain meaningful changes."
    ),
}


def build_prompt(task: str, user_input: str) -> str:
    """Create a focused prompt for the selected coding task."""
    instruction = TASK_INSTRUCTIONS[task]
    return (
        f"You are a helpful Python coding assistant.\n"
        f"Task: {task}\n"
        f"Instructions: {instruction}\n\n"
        f"User input:\n{user_input}\n\n"
        "Use readable formatting. Put code in fenced code blocks."
    )


def generate_response(prompt: str) -> str:
    """Send a request only to an Ollama server running on this machine."""
    host = urlparse(OLLAMA_BASE_URL).hostname
    if host not in LOCAL_OLLAMA_HOSTS:
        raise RuntimeError(
            "Local-only mode is enabled. Remote Ollama endpoints are blocked; "
            "set OLLAMA_BASE_URL to a localhost address to use local Ollama."
        )

    payload = json.dumps(
        {"model": MODEL_NAME, "prompt": prompt, "stream": False}
    ).encode("utf-8")
    request = Request(
        f"{OLLAMA_BASE_URL}/api/generate",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urlopen(request, timeout=300) as response:
            result = json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        details = error.read().decode("utf-8", errors="replace").strip()
        raise RuntimeError(
            f"Ollama returned HTTP {error.code}: {details or error.reason}"
        ) from error
    except (URLError, TimeoutError) as error:
        raise RuntimeError(
            f"Could not reach local Ollama at {OLLAMA_BASE_URL}. In Hugging "
            "Face Spaces, localhost refers to the hosted container, not your "
            "computer. This app does not send prompts to remote model "
            "endpoints. Run the app locally with Ollama to get answers."
        ) from error
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise RuntimeError("Ollama returned an invalid response.") from error

    if not isinstance(result, dict):
        raise RuntimeError("Ollama returned an unexpected response format.")

    answer = result.get("response")
    if not isinstance(answer, str) or not answer.strip():
        raise RuntimeError("Ollama returned an empty or unexpected response.")
    return answer.strip()


@spaces.GPU
def answer(task: str, user_input: str) -> str:
    """Validate the request and return a model answer or readable error."""
    if not user_input or not user_input.strip():
        return "Enter a coding request or paste some code first."

    try:
        return generate_response(build_prompt(task, user_input.strip()))
    except RuntimeError as error:
        return f"**Request failed:** {error}"


with gr.Blocks(title="SaiCodes Code Assistant") as demo:
    gr.Markdown(
        "# SaiCodes Code Assistant\n"
        "Prompts are sent only to Ollama running locally; remote model "
        "endpoints are blocked."
    )
    task = gr.Dropdown(
        choices=list(TASK_INSTRUCTIONS),
        value="Generate Code",
        label="Choose a task",
    )
    user_input = gr.Textbox(
        label="Enter a coding request or paste your code",
        lines=12,
        placeholder="For example: Write a function that checks whether a number is prime.",
    )
    submit = gr.Button("Ask SaiCodes", variant="primary")
    output = gr.Markdown(label="Response")
    submit.click(answer, inputs=[task, user_input], outputs=output)


if __name__ == "__main__":
    demo.launch()
