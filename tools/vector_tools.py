import requests
import os

API_URL = os.environ.get("API_URL", "http://localhost:8000")

def semantic_search(vector_repo_id: str, query: str) -> str:
    """Performs a semantic search across the codebase for snippets similar to the query.

    Args:
        vector_repo_id: The identifier of the repository.
        query: The natural language query or code snippet to search for.

    Returns:
        A string containing semantically similar code snippets, or an error message
        if the search could not be completed.
    """
    try:
        response = requests.post(f"{API_URL}/tools/vector/query", json={
            "vector_repo_id": vector_repo_id,
            "query": query
        })
        response.raise_for_status()
        return response.json()["content"]
    except requests.exceptions.RequestException as e:
        return f"Error: Could not complete semantic search. {e}"