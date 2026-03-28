# Gemini ADK Agent

A minimal sample project demonstrating a Google Gemini ADK classifier agent with a FastAPI UI.

## Project overview

This repository defines a Gemini ADK agent in `agent.py` and exposes a simple web interface in `app.py`.
The agent classifies arbitrary text into one of three labels:

- `Spam`
- `Content`
- `Feedback`

## Repository contents

- `agent.py` — defines the Gemini ADK agent as `root_agent`.
- `app.py` — FastAPI web application and Gemini ADK runner.
- `requirements.txt` — Python package dependencies.
- `templates/index.html` — HTML UI template.

## Requirements

- Python 3.8 or later
- Google Gemini ADK credentials
- `pip`

## Install dependencies

```bash
pip install -r requirements.txt
```

## Configure credentials

Set one of the following environment variables before running the app:

- `GOOGLE_API_KEY`
- `GEMINI_API_KEY`

Example (PowerShell):

```powershell
$env:GOOGLE_API_KEY = "your-api-key-here"
```

Example (Git Bash / WSL / macOS / Linux):

```bash
export GOOGLE_API_KEY="your-api-key-here"
```

> Note: `app.py` currently includes a placeholder API key assignment for local testing. Replace it with a secure credential flow before using this project in production.

## Run the app

Start the FastAPI server with:

```bash
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

Open the UI at:

```text
http://127.0.0.1:8000
```

## How it works

- `app.py` creates a `Runner` using `root_agent` from `agent.py`.
- The web UI sends text to `/classify`.
- The agent processes the text and returns a classification label.

## Agent definition

`agent.py` defines the agent as:

- `name`: `gemini_adk_agent`
- `model`: `gemini-2.5-flash`
- `description`: `A text classifier for Spam, Content, or Feedback.`
- `instruction`: `Analyze the input and return ONLY one word: 'Spam', 'Content', or 'Feedback'.`

## Usage example

Import the agent directly in Python:

```python
from agent import root_agent

print(root_agent.name)
print(root_agent.description)
```

## Customize the classifier

To change the agent behavior, edit `agent.py` and update the `Agent` constructor values.

Recommended fields to adjust:

- `name`
- `model`
- `description`
- `instruction`

## Dependencies

This project depends on:

- `fastapi`
- `jinja2`
- `python-multipart`
- `google-adk`
- `google-genai`
- `google-cloud-aiplatform`
- `uvicorn`

## Security reminder

Never store real API keys in source control. Use environment variables or a secrets manager in production.
