import requests
import os

API_URL = os.environ.get("API_URL", "http://localhost:8000")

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
    try:
        response = requests.post(f"{API_URL}/tools/git/get-content", json={
            "repo_id": repo_id,
            "path": file_path,
            "ref": branch_name
        })
        response.raise_for_status()
        return response.json()["content"]
    except requests.exceptions.RequestException as e:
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
    try:
        response = requests.post(f"{API_URL}/tools/git/get-content", json={
            "repo_id": repo_id,
            "path": dir_path,
            "ref": branch_name
        })
        response.raise_for_status()
        return response.json()["content"]
    except requests.exceptions.RequestException as e:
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
    try:
        response = requests.post(f"{API_URL}/tools/git/get-tree", json={
            "repo_id": repo_id,
            "ref": branch_name
        })
        response.raise_for_status()
        return response.json()["tree"]
    except requests.exceptions.RequestException as e:
        return f"Error: Could not retrieve repository tree. {e}"
