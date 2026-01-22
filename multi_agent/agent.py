import os
from dotenv import load_dotenv
from google.genai import types
from .prompt import PROMPT_SYSTEM
from google.adk.agents.llm_agent import Agent
from google.adk.tools.agent_tool import AgentTool
from .agent_vertex_search.agent import agent_vertex
from .agent_google_search.agent import agent_google

load_dotenv()
MODEL_AGENT = os.environ.get("MODEL", "gemini-2.5-pro")

root_agent = Agent(
    name="agente_orquestrador",
    model=MODEL_AGENT,
    generate_content_config = types.GenerateContentConfig(temperature=0.5),
    instruction=PROMPT_SYSTEM,
    tools=[
        AgentTool(agent=agent_vertex),
        AgentTool(agent=agent_google)
    ]
)