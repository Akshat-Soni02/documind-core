from google.adk.agents import LlmAgent
from tools.git_tools import get_file_content, get_dir_content,get_repo_tree
from tools.vector_tools import semantic_search
from typing import List
from pydantic import BaseModel, Field
from api_doc_agent.prompt import API_DOC_AGENT_INSTRUCTIONS

class ApiDocAgentOutput(BaseModel):
    diffs: List[str] = Field(
        description="List containing a single unified diff string (or empty if no changes). "
                    "Maintains consistent output structure with other agents."
    )

# Define the agent
api_doc_agent = LlmAgent(
    name="api_doc_agent",
    model="gemini-2.0-flash-001",
    description=(
        "An expert agent specializing in API documentation, with a focus on Swagger (OpenAPI) specifications. "
        "It provides insights and answers to ensure high-quality, well-documented APIs."
    ),
    instruction=API_DOC_AGENT_INSTRUCTIONS,
    tools=[
        get_file_content,
        get_dir_content,
        semantic_search,
        get_repo_tree
    ],
    output_model=ApiDocAgentOutput
)