from google.adk.agents import LlmAgent
from tools.git_tools import get_file_content, get_dir_content, get_repo_tree
from tools.vector_tools import semantic_search
from tools.diff_tools import validate_diff
from typing import List, Dict
from pydantic import BaseModel, Field
from test_gen_agent.prompt import TEST_GEN_INSTRUCTIONS
from google.genai import types
from google.adk.planners import BuiltInPlanner


class TestAgentOutput(BaseModel):
    diffs: List[str] = Field(
        description="List containing a single unified diff string (or empty if no changes). "
    )

generate_content_config=types.GenerateContentConfig(
    temperature=0.5,
)

# use PlanReActPlanner(), for those models who doesn't have thinking capability by default

class RepoInfo(BaseModel):
    repo_id: str = Field(description="The ID of the repository.")
    vector_repo_id: str = Field(description="The vector ID of the repository for semantic search.")
    branch_name: str = Field(description="The name of the working branch.")

class FileChange(BaseModel):
    filename: str = Field(description="Path to the changed file in repository.")
    before_content: str = Field(description="Content of the file before the change.")
    after_content: str = Field(description="Content of the file after the change.")

class TestAgentInput(BaseModel):
    repo: RepoInfo = Field(description="Repository information.")
    files: List[FileChange] = Field(description="List of changed files with before and after content.")

# Define the agent

root_agent = LlmAgent(
    name="test_gen_agent",
    model="gemini-2.5-flash",
    description=(
        "Autonomously analyzes source code diffs and generates the corresponding diff patch "
        "to add, update, or remove tests, ensuring the test suite remains synchronized with the code."
    ),
    instruction=TEST_GEN_INSTRUCTIONS,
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
    output_schema=TestAgentOutput,
    input_schema=TestAgentInput
)