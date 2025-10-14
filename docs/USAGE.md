# DocuMind Core Usage Guide

This guide provides comprehensive instructions for using DocuMind Core agents and tools effectively.

## Table of Contents

- [Quick Start](#quick-start)
- [Configuration](#configuration)
- [Agent Usage](#agent-usage)
- [Tool Usage](#tool-usage)
- [Best Practices](#best-practices)
- [Troubleshooting](#troubleshooting)
- [Examples](#examples)

## Quick Start

### 1. Installation

```bash
# Install DocuMind Core
pip install documind-core

# Or install from source
git clone https://gitlab.com/aivolve1/documind-core.git
cd documind-core
pip install -e .
```

### 2. Basic Setup

```bash
# Set environment variables
export TOOLS_URL="https://your-tools-api-url"
export GITHUB_TOKEN="your-github-token"  # Optional
export VECTOR_API_KEY="your-vector-api-key"  # Optional
```

### 3. First Run

```python
from agents_root.api_doc_agent.agent import root_agent as api_agent

# Basic usage
input_data = {
    "repo": {
        "repo_id": "myorg/myrepo",
        "vector_repo_id": "myrepo-vector",
        "branch_name": "main"
    },
    "files": [
        {
            "filename": "src/api/users.py",
            "before_content": "# Original content",
            "after_content": "# Updated content with new endpoint"
        }
    ]
}

result = api_agent.run(input_data)
print(result.diffs)
```

## Configuration

### Environment Variables

| Variable | Required | Default | Description | Example |
|----------|----------|---------|-------------|---------|
| `TOOLS_URL` | Yes | - | Base URL for tools API | `https://api.tools.com` |
| `GITHUB_TOKEN` | No | - | GitHub API token | `ghp_xxx` |
| `VECTOR_API_KEY` | No | - | Vector database API key | `vec_xxx` |
| `LOG_LEVEL` | No | `INFO` | Logging level | `DEBUG`, `INFO`, `WARNING`, `ERROR` |
| `TIMEOUT` | No | `30` | Request timeout in seconds | `60` |

### Configuration File

Create a `.env` file in your project root:

```bash
# .env
TOOLS_URL=https://api.tools.com
GITHUB_TOKEN=ghp_your_token_here
VECTOR_API_KEY=vec_your_key_here
LOG_LEVEL=INFO
TIMEOUT=30
```

## Agent Usage

### API Documentation Agent

The API Documentation Agent maintains Swagger/OpenAPI specifications based on code changes.

#### Basic Usage

```python
from agents_root.api_doc_agent.agent import root_agent as api_agent

input_data = {
    "repo": {
        "repo_id": "myorg/myapi",
        "vector_repo_id": "myapi-vector",
        "branch_name": "feature/new-endpoint"
    },
    "files": [
        {
            "filename": "src/routes/users.py",
            "before_content": "# Original route definitions",
            "after_content": "# Original routes + new /users/{id}/profile endpoint"
        }
    ]
}

result = api_agent.run(input_data)
```

#### Advanced Usage

```python
# Multiple file changes
input_data = {
    "repo": {
        "repo_id": "myorg/myapi",
        "vector_repo_id": "myapi-vector",
        "branch_name": "feature/major-update"
    },
    "files": [
        {
            "filename": "src/routes/users.py",
            "before_content": "# Original content",
            "after_content": "# Updated content"
        },
        {
            "filename": "src/models/user.py",
            "before_content": "# Original model",
            "after_content": "# Updated model with new fields"
        }
    ]
}

result = api_agent.run(input_data)
```

### Architecture Diagram Agent

The Architecture Diagram Agent generates and maintains Mermaid.js architecture diagrams.

#### Basic Usage

```python
from agents_root.arch_dia_agent.agent import arch_dia_agent

input_data = {
    "repo": {
        "repo_id": "myorg/monolith",
        "vector_repo_id": "monolith-vector",
        "branch_name": "feature/microservice-split"
    },
    "files": [
        {
            "filename": "src/services/payment.py",
            "before_content": "# Monolithic payment service",
            "after_content": "# Microservice payment service with external API calls"
        }
    ]
}

result = arch_dia_agent.run(input_data)
```

#### Diagram Types

The agent can generate various diagram types:

- **Flowcharts**: Component relationships and data flow
- **Class Diagrams**: Object-oriented architecture
- **Sequence Diagrams**: Interaction flows
- **State Diagrams**: State-based systems

### Test Generation Agent

The Test Generation Agent creates and updates test suites based on code changes.

#### Basic Usage

```python
from agents_root.test_gen_agent.agent import root_agent as test_agent

input_data = {
    "repo": {
        "repo_id": "myorg/validation",
        "vector_repo_id": "validation-vector",
        "branch_name": "feature/email-validation"
    },
    "files": [
        {
            "filename": "src/validators/user.py",
            "before_content": "# Basic user validation",
            "after_content": "# Enhanced validation with email format checking"
        }
    ]
}

result = test_agent.run(input_data)
```

#### Supported Testing Frameworks

- **Python**: pytest, unittest
- **JavaScript**: Jest, Mocha
- **Java**: JUnit, TestNG
- **Go**: Go testing package
- **Rust**: Rust testing framework

## Tool Usage

### Git Tools

#### Get File Content

```python
from tools.git_tools import get_file_content

content = get_file_content(
    repo_id="myorg/myrepo",
    file_path="src/main.py",
    branch_name="main"
)
print(content)
```

#### Get Directory Content

```python
from tools.git_tools import get_dir_content

content = get_dir_content(
    repo_id="myorg/myrepo",
    dir_path="src/",
    branch_name="main"
)
print(content)
```

#### Get Repository Tree

```python
from tools.git_tools import get_repo_tree

tree = get_repo_tree(
    repo_id="myorg/myrepo",
    branch_name="main"
)
print(tree)
```

### Vector Tools

#### Semantic Search

```python
from tools.vector_tools import semantic_search

results = semantic_search(
    vector_repo_id="myrepo-vector",
    query="authentication middleware"
)
print(results)
```

#### Advanced Search Queries

```python
# Search for specific patterns
results = semantic_search(
    vector_repo_id="myrepo-vector",
    query="import statements"
)

# Search for error handling
results = semantic_search(
    vector_repo_id="myrepo-vector",
    query="error handling try catch"
)

# Search for API endpoints
results = semantic_search(
    vector_repo_id="myrepo-vector",
    query="API endpoints routes"
)
```

## Best Practices

### 1. Input Preparation

- **Complete Context**: Provide complete file content, not just diffs
- **Meaningful Names**: Use descriptive repository and branch names
- **Consistent Formatting**: Maintain consistent code formatting

### 2. Agent Selection

- **API Changes**: Use API Documentation Agent for endpoint modifications
- **Architecture Changes**: Use Architecture Diagram Agent for structural changes
- **Code Changes**: Use Test Generation Agent for functionality changes

### 3. Error Handling

```python
try:
    result = api_agent.run(input_data)
    if result.diffs:
        print("Documentation updated successfully")
    else:
        print("No changes needed")
except Exception as e:
    print(f"Error: {e}")
```

### 4. Performance Optimization

- **Batch Operations**: Process multiple files in a single request
- **Caching**: Cache frequently accessed data
- **Async Operations**: Use async/await for concurrent operations

### 5. Security Considerations

- **Token Management**: Store API tokens securely
- **Input Validation**: Validate all inputs before processing
- **Output Sanitization**: Sanitize generated content

## Troubleshooting

### Common Issues

#### 1. Authentication Errors

```bash
# Error: Invalid API token
# Solution: Check token validity and permissions
export GITHUB_TOKEN="valid_token_here"
```

#### 2. Repository Access Issues

```bash
# Error: Repository not found
# Solution: Verify repository ID and access permissions
# Check: repo_id format (owner/repo)
```

#### 3. Vector Search Failures

```bash
# Error: Vector search timeout
# Solution: Check vector database connectivity
# Verify: VECTOR_API_KEY is valid
```

#### 4. Model Generation Issues

```bash
# Error: Model generation failed
# Solution: Check Google ADK configuration
# Verify: Model access and quotas
```

### Debug Mode

Enable debug logging for detailed information:

```python
import logging
logging.basicConfig(level=logging.DEBUG)

# Your agent calls here
result = api_agent.run(input_data)
```

### Health Checks

Check system health:

```python
# Check agent health
from agents_root.api_doc_agent.agent import root_agent as api_agent

try:
    # Simple health check
    test_input = {
        "repo": {
            "repo_id": "test/repo",
            "vector_repo_id": "test-vector",
            "branch_name": "main"
        },
        "files": []
    }
    result = api_agent.run(test_input)
    print("Agent is healthy")
except Exception as e:
    print(f"Agent health check failed: {e}")
```

## Examples

### Complete Workflow Example

```python
#!/usr/bin/env python3
"""
Complete DocuMind Core workflow example
"""

import os
from agents_root.api_doc_agent.agent import root_agent as api_agent
from agents_root.arch_dia_agent.agent import arch_dia_agent
from agents_root.test_gen_agent.agent import root_agent as test_agent

def main():
    # Configuration
    repo_info = {
        "repo_id": "myorg/myproject",
        "vector_repo_id": "myproject-vector",
        "branch_name": "feature/comprehensive-update"
    }
    
    # File changes
    files = [
        {
            "filename": "src/api/users.py",
            "before_content": "# Original user API",
            "after_content": "# Updated user API with new endpoints"
        },
        {
            "filename": "src/services/auth.py",
            "before_content": "# Basic authentication",
            "after_content": "# Enhanced authentication with JWT"
        }
    ]
    
    input_data = {
        "repo": repo_info,
        "files": files
    }
    
    # Generate API documentation
    print("Generating API documentation...")
    api_result = api_agent.run(input_data)
    print(f"API docs: {len(api_result.diffs)} diffs generated")
    
    # Generate architecture diagram
    print("Generating architecture diagram...")
    arch_result = arch_dia_agent.run(input_data)
    print(f"Architecture: {len(arch_result.diffs)} diffs generated")
    
    # Generate tests
    print("Generating tests...")
    test_result = test_agent.run(input_data)
    print(f"Tests: {len(test_result.diffs)} diffs generated")
    
    # Output results
    print("\n=== RESULTS ===")
    for i, diff in enumerate(api_result.diffs):
        print(f"API Diff {i+1}:")
        print(diff)
        print("-" * 50)
    
    for i, diff in enumerate(arch_result.diffs):
        print(f"Architecture Diff {i+1}:")
        print(diff)
        print("-" * 50)
    
    for i, diff in enumerate(test_result.diffs):
        print(f"Test Diff {i+1}:")
        print(diff)
        print("-" * 50)

if __name__ == "__main__":
    main()
```

### Integration Example

```python
#!/usr/bin/env python3
"""
Integration with CI/CD pipeline
"""

import sys
import json
from agents_root.api_doc_agent.agent import root_agent as api_agent

def process_pull_request(pr_data):
    """Process a pull request and generate documentation updates"""
    
    # Extract PR information
    repo_id = pr_data["repository"]["full_name"]
    branch_name = pr_data["head"]["ref"]
    vector_repo_id = f"{repo_id.replace('/', '-')}-vector"
    
    # Process changed files
    files = []
    for file in pr_data["files"]:
        if file["status"] in ["added", "modified"]:
            files.append({
                "filename": file["filename"],
                "before_content": file.get("previous_content", ""),
                "after_content": file.get("content", "")
            })
    
    # Generate documentation updates
    input_data = {
        "repo": {
            "repo_id": repo_id,
            "vector_repo_id": vector_repo_id,
            "branch_name": branch_name
        },
        "files": files
    }
    
    result = api_agent.run(input_data)
    return result.diffs

def main():
    # Read PR data from stdin
    pr_data = json.loads(sys.stdin.read())
    
    # Process PR
    diffs = process_pull_request(pr_data)
    
    # Output results
    print(json.dumps({"diffs": diffs}))

if __name__ == "__main__":
    main()
```

---

This usage guide provides comprehensive instructions for using DocuMind Core effectively. For additional examples and advanced usage patterns, refer to the individual agent documentation and the project's example directory.
