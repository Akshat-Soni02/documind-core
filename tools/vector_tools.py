import requests
import os
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

API_URL = os.environ.get("TOOLS_URL")

def semantic_search(vector_repo_id: str, query: str) -> str:
    """Performs a semantic search across the codebase for snippets similar to the query.

    Args:
        vector_repo_id: The identifier of the repository.
        query: The natural language query or code snippet to search for.

    Returns:
        A string containing semantically similar code snippets, or an error message
        if the search could not be completed.
    """
    logger.info(f"Performing semantic search: vector_repo_id={vector_repo_id}, query={query}")
    try:
        response = requests.post(f"{API_URL}/tools/vector/query", json={
            "vector_repo_id": vector_repo_id,
            "query": query
        })
        response.raise_for_status()
        content = response.json()["content"]
        logger.info(f"Successfully completed semantic search for query: {query}")
        return content
    except requests.exceptions.HTTPError as e:
        error_message = e.response.json().get('error', 'Unknown API error')
        logger.error(f"Error during semantic search for query '{query}': {error_message} (Status: {e.response.status_code})")
        return f"Error: {error_message}"
    except requests.exceptions.RequestException as e:
        logger.error(f"Error during semantic search for query '{query}': {e}")
        return f"Error: Could not complete semantic search. {e}"