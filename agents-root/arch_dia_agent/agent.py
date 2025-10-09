from google.adk.agents import LlmAgent
from tools.git_tools import get_file_content, get_dir_content, get_repo_tree
from tools.vector_tools import semantic_search
from arch_dia_agent.prompt import MERMAID_DIAGRAM_AGENT_INSTRUCTIONS
from pydantic import BaseModel, Field
from typing import List

class ArchDiaAgentOutput(BaseModel):
    mermaid_diagram:  List[str] = Field(
        description="Complete Mermaid.js diagram code that represents the system architecture. "
        "Should include proper ```mermaid and ``` markers."
    )

# Define the agent
arch_dia_agent = LlmAgent(
    name="arch_dia_agent",
    model="gemini-2.0-flash-001",
    description=(
        "An autonomous, world-class Architecture Diagram Engineer specializing in generating comprehensive, "
        "accurate Mermaid.js architecture diagrams that perfectly represent system structure, components, and relationships."
    ),
    instruction=MERMAID_DIAGRAM_AGENT_INSTRUCTIONS,
    tools=[
        get_file_content,
        get_dir_content,
        get_repo_tree,
        semantic_search
    ],
    output_schema=ArchDiaAgentOutput
)