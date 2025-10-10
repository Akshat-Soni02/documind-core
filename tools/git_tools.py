import requests
import os
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

API_URL = os.environ.get("TOOLS_URL")

def get_file_content(repo_id: str, file_path: str, branch_name: str) -> str:
    """Fetches the content of a single file from a Git repository.

    Args:
        repo_id: The identifier of the repository.
        file_path: The full path to the file within the repository (e.g., 'src/main.py').
        branch_name: The Git branch name

    Returns:
        A string containing the content of the file, or an error message if the
        file could not be retrieved.
    """
    logger.info(f"Fetching file content: repo_id={repo_id}, file_path={file_path}, branch_name={branch_name}")
    try:
        response = requests.post(f"{API_URL}/tools/git/get-content", json={
            "repo_id": repo_id,
            "path": file_path,
            "ref": branch_name
        })
        response.raise_for_status()
        content = response.json()["content"]
        logger.info(f"Successfully fetched file content for {file_path}")
        return content
    except requests.exceptions.HTTPError as e:
        error_message = e.response.json().get('error', 'Unknown API error')
        logger.error(f"Error fetching file content for {file_path}: {error_message} (Status: {e.response.status_code})")
        return f"Error: {error_message}"
    except requests.exceptions.RequestException as e:
        logger.error(f"Error fetching file content for {file_path}: {e}")
        return f"Error: Could not retrieve file content. {e}"

def get_dir_content(repo_id: str, dir_path: str, branch_name: str) -> str:
    """Fetches the contents of a directory from a Git repository.

    Args:
        repo_id: The identifier of the repository (e.g., 'owner/repo').
        dir_path: The full path to the directory within the repository (e.g., 'src/utils').
        branch_name: The Git branch name to use.

    Returns:
        A string containing a list of files and directories, or an error message
        if the directory contents could not be retrieved.
    """
    logger.info(f"Fetching directory content: repo_id={repo_id}, dir_path={dir_path}, branch_name={branch_name}")
    try:
        response = requests.post(f"{API_URL}/tools/git/get-content", json={
            "repo_id": repo_id,
            "path": dir_path,
            "ref": branch_name
        })
        response.raise_for_status()
        content = response.json()["content"]
        logger.info(f"Successfully fetched directory content for {dir_path}")
        return content
    except requests.exceptions.HTTPError as e:
        error_message = e.response.json().get('error', 'Unknown API error')
        logger.error(f"Error fetching directory content for {dir_path}: {error_message} (Status: {e.response.status_code})")
        return f"Error: {error_message}"
    except requests.exceptions.RequestException as e:
        logger.error(f"Error fetching directory content for {dir_path}: {e}")
        return f"Error: Could not retrieve directory content. {e}"

def get_repo_tree(repo_id: str, branch_name: str) -> str:
    """Fetches the file and directory tree of a Git repository.

    Args:
        repo_id: The identifier of the repository (e.g., 'owner/repo').
        branch_name: The Git branch name.

    Returns:
        A string representing the repository's file tree, or an error message if
        the tree could not be retrieved.
    """
    logger.info(f"Fetching repository tree: repo_id={repo_id}, branch_name={branch_name}")
    try:
        response = requests.post(f"{API_URL}/tools/git/get-tree", json={
            "repo_id": repo_id,
            "ref": branch_name
        })
        response.raise_for_status()
        tree = response.json()["content"]
        logger.info(f"Successfully fetched repository tree for repo_id={repo_id}")
        return tree
    except requests.exceptions.HTTPError as e:
        error_message = e.response.json().get('error', 'Unknown API error')
        logger.error(f"Error fetching repository tree for repo_id={repo_id}: {error_message} (Status: {e.response.status_code})")
        return f"Error: {error_message}"
    except requests.exceptions.RequestException as e:
        logger.error(f"Error fetching repository tree for repo_id={repo_id}: {e}")
        return f"Error: Could not retrieve repository tree. {e}"
