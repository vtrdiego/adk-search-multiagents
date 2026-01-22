import os
from dotenv import load_dotenv
from google.genai import types
from google.adk.agents.llm_agent import Agent
from google.adk.tools import VertexAiSearchTool

load_dotenv()
PROJECT_ID = os.environ["PROJECT_ID"]
LOCATION = os.environ["LOCATION"]
MODEL_AGENT = os.environ.get("MODEL", "gemini-2.0-flash")
DATA_STORE_ID = os.environ["VERTEX_DATASTORE"]
DATA_STORE_PATH = f"projects/{PROJECT_ID}/locations/{LOCATION}/collections/default_collection/dataStores/{DATA_STORE_ID}"
vertex_search_tool = VertexAiSearchTool(data_store_id=DATA_STORE_PATH)

agent_vertex = Agent(
    name="agente_vertex",
    model=MODEL_AGENT,
    description="Agente que responde a perguntas usando um repositório de dados específico do Vertex AI Search.",
    generate_content_config = types.GenerateContentConfig(temperature=0),
    tools=[vertex_search_tool]
)