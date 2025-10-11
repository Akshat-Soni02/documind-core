# DocuMind Core

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Google ADK](https://img.shields.io/badge/Google-ADK-green.svg)](https://github.com/google/adk)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

DocuMind Core is an intelligent documentation automation platform that leverages AI agents to maintain and generate comprehensive project documentation. Built on Google's Agent Development Kit (ADK), it provides specialized agents for API documentation, architecture diagrams, and test generation.

## 🚀 Features

### 🤖 AI-Powered Agents

- **API Documentation Agent**: Automatically maintains Swagger/OpenAPI specifications based on code changes
- **Architecture Diagram Agent**: Generates and maintains Mermaid.js architecture diagrams
- **Test Generation Agent**: Creates and updates test suites to match source code changes

### 🛠️ Core Capabilities

- **Semantic Code Analysis**: Uses vector-based semantic search to understand code relationships
- **Git Integration**: Seamlessly integrates with Git repositories for file and tree operations
- **Unified Diff Generation**: Produces precise, syntactically correct patches for documentation updates
- **Multi-Format Support**: Handles YAML, JSON, and Mermaid diagram formats
- **Context-Aware Updates**: Maintains consistency with existing documentation styles and conventions

## 📋 Table of Contents

- [Installation](#installation)
- [Quick Start](#quick-start)
- [Architecture](#architecture)
- [Agents](#agents)
- [Tools](#tools)
- [Configuration](#configuration)
- [Usage Examples](#usage-examples)
- [API Reference](#api-reference)
- [Contributing](#contributing)
- [License](#license)

## 🛠️ Installation

### Prerequisites

- Python 3.9 or higher
- Git access to target repositories
- Vector database setup (for semantic search)

### Install from Source

```bash
# Clone the repository
git clone https://gitlab.com/aivolve1/documind-core.git
cd documind-core

# Install dependencies
pip install -r requirements.txt

# Install the package
pip install -e .
```

### Dependencies

Core dependencies include:
- `google-adk`: Google's Agent Development Kit
- `requests`: HTTP client for API interactions
- `setuptools`: Package management

## 🚀 Quick Start

### Basic Setup

1. **Set Environment Variables**:
   ```bash
   export TOOLS_URL="https://your-tools-api-url"
   ```

2. **Initialize an Agent**:
   ```python
   from agents_root.api_doc_agent.agent import root_agent as api_agent
   
   # Configure input
   input_data = {
       "repo": {
           "repo_id": "owner/repository",
           "vector_repo_id": "vector-repo-id",
           "branch_name": "main"
       },
       "files": [
           {
               "filename": "src/api/users.py",
               "before_content": "# Old content",
               "after_content": "# New content"
           }
       ]
   }
   
   # Generate documentation updates
   result = api_agent.run(input_data)
   ```

## 🏗️ Architecture

DocuMind Core follows a modular agent-based architecture:

```
documind-core/
├── agents-root/           # AI Agent implementations
│   ├── api_doc_agent/    # API documentation agent
│   ├── arch_dia_agent/   # Architecture diagram agent
│   └── test_gen_agent/   # Test generation agent
├── tools/                # Shared utility tools
│   ├── git_tools.py      # Git repository operations
│   └── vector_tools.py   # Semantic search capabilities
└── setup.py             # Package configuration
```

### Key Components

- **Agents**: Specialized AI models for different documentation tasks
- **Tools**: Reusable utilities for Git operations and semantic search
- **Schemas**: Pydantic models for input/output validation
- **Prompts**: Detailed instructions for each agent's behavior

## 🤖 Agents

### API Documentation Agent

**Purpose**: Maintains Swagger/OpenAPI specifications automatically.

**Capabilities**:
- Analyzes code changes to identify API modifications
- Updates OpenAPI/Swagger files with new endpoints, parameters, and schemas
- Maintains consistency with existing documentation styles
- Supports both Swagger 2.0 and OpenAPI 3.x formats

**Usage**:
```python
from agents_root.api_doc_agent.agent import root_agent

# Input schema: APIDocAgentInput
# Output schema: ApiDocAgentOutput (unified diffs)
```

### Architecture Diagram Agent

**Purpose**: Generates and maintains Mermaid.js architecture diagrams.

**Capabilities**:
- Creates comprehensive system architecture diagrams
- Updates existing diagrams based on code changes
- Supports multiple diagram types (flowcharts, class diagrams, sequence diagrams)
- Analyzes component relationships and data flow

**Usage**:
```python
from agents_root.arch_dia_agent.agent import arch_dia_agent

# Input schema: ArchDiaAgentInput
# Output schema: ArchDiaAgentOutput (unified diffs)
```

### Test Generation Agent

**Purpose**: Automatically generates and updates test suites.

**Capabilities**:
- Analyzes source code changes to determine test requirements
- Generates comprehensive test cases covering edge cases and error conditions
- Maintains consistency with existing testing frameworks and conventions
- Supports multiple testing frameworks (pytest, jest, junit, etc.)

**Usage**:
```python
from agents_root.test_gen_agent.agent import root_agent

# Input schema: TestAgentInput
# Output schema: TestAgentOutput (unified diffs)
```

## 🛠️ Tools

### Git Tools (`git_tools.py`)

Provides essential Git repository operations:

- `get_file_content(repo_id, file_path, branch_name)`: Retrieves file contents
- `get_dir_content(repo_id, dir_path, branch_name)`: Lists directory contents
- `get_repo_tree(repo_id, branch_name)`: Gets complete repository structure

### Vector Tools (`vector_tools.py`)

Enables semantic code analysis:

- `semantic_search(vector_repo_id, query)`: Performs semantic search across codebase

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `TOOLS_URL` | Base URL for tools API | Yes |

### Agent Configuration

Each agent uses Google's Gemini 2.5 Flash Lite model with:
- Temperature: 0.9 (for creative output)
- Thinking budget: 1024 tokens
- Built-in planner for complex reasoning

## 📖 Usage Examples

### API Documentation Update

```python
from agents_root.api_doc_agent.agent import root_agent

# Example: Adding a new API endpoint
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

result = root_agent.run(input_data)
# Returns unified diffs for swagger.yaml updates
```

### Architecture Diagram Generation

```python
from agents_root.arch_dia_agent.agent import arch_dia_agent

# Example: Updating architecture after adding microservice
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
# Returns unified diffs for architecture.mmd updates
```

### Test Suite Updates

```python
from agents_root.test_gen_agent.agent import root_agent

# Example: Adding tests for new validation logic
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

result = root_agent.run(input_data)
# Returns unified diffs for test_user.py updates
```

## 📚 API Reference

### Input Schemas

All agents share common input structure:

```python
class RepoInfo(BaseModel):
    repo_id: str
    vector_repo_id: str
    branch_name: str

class FileChange(BaseModel):
    filename: str
    before_content: str
    after_content: str

class AgentInput(BaseModel):
    repo: RepoInfo
    files: List[FileChange]
```

### Output Schemas

All agents return unified diff format:

```python
class AgentOutput(BaseModel):
    diffs: List[str]  # List of unified diff strings
```

### Error Handling

- All tools return error messages prefixed with "Error:"
- HTTP errors include status codes and detailed messages
- Network failures are gracefully handled with descriptive messages

## 🤝 Contributing

We welcome contributions! Please follow these guidelines:

### Development Setup

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Install development dependencies: `pip install -r requirements.txt`
4. Make your changes
5. Run tests: `python -m pytest tests/`
6. Commit your changes: `git commit -m 'Add amazing feature'`
7. Push to the branch: `git push origin feature/amazing-feature`
8. Open a Pull Request

### Code Style

- Follow PEP 8 for Python code
- Use type hints for all function parameters and return values
- Write comprehensive docstrings for all public functions
- Maintain consistent naming conventions

### Testing

- Write unit tests for new functionality
- Ensure all existing tests pass
- Test with multiple repository types and configurations

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Documentation**: Check this README and inline code documentation
- **Issues**: Report bugs and request features via [GitLab Issues](https://gitlab.com/aivolve1/documind-core/-/issues)
- **Discussions**: Join community discussions in [GitLab Discussions](https://gitlab.com/aivolve1/documind-core/-/discussions)

## 🗺️ Roadmap

- [ ] Support for additional documentation formats (Markdown, AsciiDoc)
- [ ] Integration with popular CI/CD platforms
- [ ] Webhook support for real-time updates
- [ ] Multi-language support for documentation generation
- [ ] Advanced diagram types (C4, PlantUML)
- [ ] Performance optimizations for large repositories

## 🙏 Acknowledgments

- Google ADK team for the powerful agent development framework
- Mermaid.js community for excellent diagramming capabilities
- OpenAPI/Swagger community for comprehensive API documentation standards

---

**DocuMind Core** - Intelligent documentation automation for modern software development.