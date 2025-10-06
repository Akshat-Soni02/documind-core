
def get_file_content(repo_path: str, file_path: str, ref: str) -> str:
    """
    Fetches the content of a single file at a specific commit or branch.

    Args:
        repo_path: Repository identifier (e.g., 'owner/repo')
        file_path: Path to file within repository (e.g., 'path/to/file.txt')
        ref: Branch name, tag, or commit SHA

    Returns:
        File content as string
    """
    # call the backend server api to get file content


def get_dir_content(repo_path: str, dir_path: str, ref: str) -> str:
    """
    Fetches the content of a directory at a specific commit or branch.
    """
    # call the backend server api to get directory content

def get_repo_tree(repo_path: str, ref: str) -> str:
    """
    Fetches the tree structure of a repository at a specific commit or branch.
    """
    # call the backend server api to get repo tree