from google.adk.agents import LlmAgent
from tools.git_tools import get_file_content, get_dir_content,get_repo_tree
from tools.vector_tools import semantic_search
from tools.diff_tools import validate_diff
from typing import List
from pydantic import BaseModel, Field
from api_doc_agent.prompt import API_DOC_AGENT_INSTRUCTIONS
from google.genai import types
from google.adk.planners import BuiltInPlanner

class ApiDocAgentOutput(BaseModel):
    diffs: List[str] = Field(
        description="List containing a single unified diff string (or empty if no changes). "
    )


generate_content_config=types.GenerateContentConfig(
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

class APIDocAgentInput(BaseModel):
    repo: RepoInfo = Field(description="Repository information.")
    files: List[FileChange] = Field(description="List of changed files with before and after content.")


# Define the agent
root_agent = LlmAgent(
    name="api_doc_agent",
    model="gemini-2.5-flash",
    description=(
        "An expert agent specializing in API documentation, with a focus on Swagger (OpenAPI) specifications. "
        "It provides insights and answers to ensure high-quality, well-documented APIs."
    ),
    instruction=API_DOC_AGENT_INSTRUCTIONS,
    tools=[
        get_file_content,
        get_dir_content,
        semantic_search,
        get_repo_tree,
        validate_diff
    ],
    planner=BuiltInPlanner(
        thinking_config=types.ThinkingConfig(
            include_thoughts=False,
            thinking_budget=1024,
        )
    ),
    output_schema=ApiDocAgentOutput,
    input_schema=APIDocAgentInput

)