from google.adk.agents import LlmAgent
from tools.git_tools import get_file_content, get_dir_content, get_repo_tree
from tools.vector_tools import semantic_search
from typing import List
from pydantic import BaseModel, Field
from test_gen_agent.prompt import TEST_GEN_INSTRUCTIONS

test_expert_agent = LlmAgent(
    name="test_expert_agent",
    model="gemini-2.0-flash-001",
    description=(
        "Autonomously analyzes source code diffs and generates the corresponding diff patch "
        "to add, update, or remove tests, ensuring the test suite remains synchronized with the code."
    ),
    instruction=TEST_GEN_INSTRUCTIONS,
    tools=[
        get_file_content,
        get_dir_content,
        semantic_search,
        get_repo_tree
    ]
)