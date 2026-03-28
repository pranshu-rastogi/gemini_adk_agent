import logging
import os

# Do not hardcode API keys in source. Use environment variables instead.
# For local testing, set GOOGLE_API_KEY or GEMINI_API_KEY before starting the app.

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from google.adk.memory.in_memory_memory_service import InMemoryMemoryService
from google.adk.runners import Runner
from google.adk.sessions.in_memory_session_service import InMemorySessionService
from google.genai import types

from agent import root_agent

# Ensure API Key is available for the ADK
api_key = os.environ.get("GOOGLE_API_KEY") or os.environ.get("GEMINI_API_KEY")
if not api_key:
    logging.warning(
        "No Gemini API key configured. Set GOOGLE_API_KEY or GEMINI_API_KEY before running."
    )

app = FastAPI(title="Gemini ADK Agent UI")
templates = Jinja2Templates(directory="templates")

session_service = InMemorySessionService()
memory_service = InMemoryMemoryService()
runner = Runner(
    agent=root_agent,
    app_name="gemini_adk_app",
    session_service=session_service,
    memory_service=memory_service,
    auto_create_session=True,
)

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "agent_name": root_agent.name,
            "agent_description": root_agent.description,
        },
    )


async def classify_text(text: str) -> str:
    content = types.Content(parts=[types.Part.from_text(text=text)])
    result = "Error: Could not classify text."

    try:
        async for event in runner.run_async(
            user_id="ui_user",
            session_id="default",
            new_message=content,
        ):
            if event.author != "user" and event.content and event.content.parts:
                parts_text = [part.text for part in event.content.parts if part.text]
                if parts_text:
                    result = " ".join(parts_text).strip()
    except Exception as e:
        logging.error("Gemini ADK inference failed: %s", e, exc_info=True)
        result = f"Error: {e}"

    return result


@app.post("/classify", response_class=HTMLResponse)
async def classify(request: Request, text: str = Form(...)):
    result = await classify_text(text)
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "agent_name": root_agent.name,
            "agent_description": root_agent.description,
            "text": text,
            "result": result,
        },
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)