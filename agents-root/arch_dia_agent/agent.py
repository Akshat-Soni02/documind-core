from google.adk.agents import LlmAgent
from tools.git_tools import get_file_content, get_dir_content, get_repo_tree
from tools.vector_tools import semantic_search
from tools.diff_tools import validate_diff
from arch_dia_agent.prompt import MERMAID_DIAGRAM_AGENT_INSTRUCTIONS
from typing import List
from pydantic import BaseModel, Field
from google.genai import types
from google.adk.planners import BuiltInPlanner

class ArchDiaAgentOutput(BaseModel):
    diffs: List[str] = Field(
        description="List containing unified diff strings for valid Mermaid diagram files. "
        "Each string must be a valid unified diff for .mmd files (or empty if no changes)."
    )

generate_content_config = types.GenerateContentConfig(
    temperature=0.5,
)

class RepoInfo(BaseModel):
    repo_id: str = Field(description="The ID of the repository.")
    vector_repo_id: str = Field(description="The vector ID of the repository for semantic search.")
    branch_name: str = Field(description="The name of the working branch.")

class FileChange(BaseModel):
    filename: str = Field(description="Path to the changed file in repository.")
    before_content: str = Field(description="Content of the file before the change.")
    after_content: str = Field(description="Content of the file after the change.")

class ArchDiaAgentInput(BaseModel):
    repo: RepoInfo = Field(description="Repository information.")
    files: List[FileChange] = Field(description="List of changed files with before and after content.")

# Define the agent
root_agent = LlmAgent(
    name="arch_dia_agent",
    model="gemini-2.5-flash",
    description=(
        "An autonomous, world-class Architecture Diagram Engineer and Mermaid Diagram Maintainer specializing in generating comprehensive, "
        "accurate Mermaid.js architecture diagrams that perfectly represent system structure, components, and relationships."
    ),
    instruction=MERMAID_DIAGRAM_AGENT_INSTRUCTIONS,
    tools=[
        get_file_content,
        get_dir_content,
        get_repo_tree,
        semantic_search,
        validate_diff
    ],
    planner=BuiltInPlanner(
        thinking_config=types.ThinkingConfig(
            include_thoughts=False,
            thinking_budget=1024,
        )
    ),
    output_schema=ArchDiaAgentOutput,
    input_schema=ArchDiaAgentInput
)