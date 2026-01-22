import os
from dotenv import load_dotenv
from google.genai import types
from google.adk.tools import google_search
from google.adk.agents.llm_agent import Agent

load_dotenv()
MODEL_AGENT = os.environ.get("MODEL", "gemini-2.0-flash")

agent_google = Agent(
    name="agente_google",
    model=MODEL_AGENT,
    description="Agente para responder perguntas usando a Busca do Google",
    generate_content_config = types.GenerateContentConfig(temperature=0),
    tools=[google_search]
)