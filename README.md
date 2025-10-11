# DocuMind Core

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Google ADK](https://img.shields.io/badge/Google-ADK-green.svg)](https://github.com/google/adk)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![CI](https://github.com/aivolve/documind-core/workflows/CI/badge.svg)](https://github.com/aivolve/documind-core/actions)
[![Coverage](https://codecov.io/gh/aivolve/documind-core/branch/main/graph/badge.svg)](https://codecov.io/gh/aivolve/documind-core)
[![Security](https://img.shields.io/badge/Security-Scan-green.svg)](SECURITY.md)

**DocuMind Core** is an intelligent documentation automation platform that leverages AI agents to maintain and generate comprehensive project documentation. Built on Google's Agent Development Kit (ADK), it provides specialized agents for API documentation, architecture diagrams, and test generation.

## 🚀 Quick Start

Get DocuMind Core running in 5 steps:

1. **Clone and Install**:
   ```bash
   git clone https://gitlab.com/aivolve1/documind-core.git
   cd documind-core
   pip install -e .
   ```

2. **Set Environment**:
   ```bash
   export TOOLS_URL="https://your-tools-api-url"
   ```

3. **Run Agent**:
   ```python
   from agents_root.api_doc_agent.agent import root_agent as api_agent
   result = api_agent.run(input_data)
   ```

4. **Check Output**:
   ```python
   print(result.diffs)
   ```

5. **Apply Changes**:
   ```bash
   git apply generated.patch
   ```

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

- [Quick Start](#-quick-start)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [API](#-api)
- [Architecture](#-architecture)
- [Testing](#-testing)
- [Deployment](#-deployment)
- [Contributing](#-contributing)
- [Security](#-security)
- [Changelog](#-changelog)
- [Authors and acknowledgment](#-authors-and-acknowledgment)
- [License](#-license)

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

### Docker Installation

```bash
# Build Docker image
docker build -t documind-core .

# Run container
docker run -e TOOLS_URL="https://your-tools-api-url" documind-core
```

### Dependencies

Core dependencies include:
- `google-adk`: Google's Agent Development Kit
- `requests`: HTTP client for API interactions
- `setuptools`: Package management

## ⚙️ Configuration

| NAME | REQUIRED | DEFAULT | EXAMPLE | DESCRIPTION |
| ---- | -------- | ------- | ------- | ----------- |
| `TOOLS_URL` | Yes | - | `https://api.tools.com` | Base URL for tools API |
| `GITHUB_TOKEN` | No | - | `ghp_xxx` | GitHub API token |
| `VECTOR_API_KEY` | No | - | `vec_xxx` | Vector database API key |
| `LOG_LEVEL` | No | `INFO` | `DEBUG` | Logging level |
| `TIMEOUT` | No | `30` | `60` | Request timeout in seconds |

### Environment Setup

Create a `.env` file:

```bash
# .env
TOOLS_URL=https://api.tools.com
GITHUB_TOKEN=ghp_your_token_here
VECTOR_API_KEY=vec_your_key_here
LOG_LEVEL=INFO
TIMEOUT=30
```

## 📖 Usage

### API Documentation Updates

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
# Returns unified diffs for swagger.yaml updates
```

### Architecture Diagram Generation

```python
from agents_root.arch_dia_agent.agent import arch_dia_agent

result = arch_dia_agent.run(input_data)
# Returns unified diffs for architecture.mmd updates
```

### Test Suite Updates

```python
from agents_root.test_gen_agent.agent import root_agent as test_agent

result = test_agent.run(input_data)
# Returns unified diffs for test files
```

## 🏗️ Architecture

DocuMind Core follows a modular agent-based architecture:

```mermaid
graph TB
    subgraph "Client Layer"
        CLI[CLI Client]
        API[HTTP API]
        SDK[Python SDK]
    end
    
    subgraph "Agent Layer"
        API_AGENT[API Documentation Agent]
        ARCH_AGENT[Architecture Diagram Agent]
        TEST_AGENT[Test Generation Agent]
    end
    
    subgraph "Tool Layer"
        GIT_TOOLS[Git Tools]
        VECTOR_TOOLS[Vector Tools]
    end
    
    subgraph "External Services"
        GIT_REPO[Git Repository]
        VECTOR_DB[Vector Database]
        ADK[Google ADK]
        GEMINI[Gemini 2.5 Flash Lite]
    end
    
    CLI --> API
    SDK --> API
    API --> API_AGENT
    API --> ARCH_AGENT
    API --> TEST_AGENT
    
    API_AGENT --> GIT_TOOLS
    API_AGENT --> VECTOR_TOOLS
    ARCH_AGENT --> GIT_TOOLS
    ARCH_AGENT --> VECTOR_TOOLS
    TEST_AGENT --> GIT_TOOLS
    TEST_AGENT --> VECTOR_TOOLS
    
    GIT_TOOLS --> GIT_REPO
    VECTOR_TOOLS --> VECTOR_DB
    
    API_AGENT --> ADK
    ARCH_AGENT --> ADK
    TEST_AGENT --> ADK
    
    ADK --> GEMINI
```

### Key Components

- **Agents**: Specialized AI models for different documentation tasks
- **Tools**: Reusable utilities for Git operations and semantic search
- **Schemas**: Pydantic models for input/output validation
- **Prompts**: Detailed instructions for each agent's behavior

## 🔌 API

DocuMind Core provides a comprehensive REST API for all agent operations. The API is fully documented using OpenAPI 3.0 specification.

### OpenAPI Specification

- **Specification**: [openapi.yaml](openapi.yaml)
- **Interactive Docs**: Available when running the API server
- **Version**: OpenAPI 3.0.3

### Key Endpoints

#### Health Check
```bash
curl -X GET "https://api.documind-core.com/v1/health"
```

#### API Documentation Agent
```bash
curl -X POST "https://api.documind-core.com/v1/agents/api-doc" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-api-key" \
  -d '{
    "repo": {
      "repo_id": "myorg/myapi",
      "vector_repo_id": "myapi-vector",
      "branch_name": "main"
    },
    "files": [
      {
        "filename": "src/api/users.py",
        "before_content": "# Original content",
        "after_content": "# Updated content"
      }
    ]
  }'
```

#### Architecture Diagram Agent
```bash
curl -X POST "https://api.documind-core.com/v1/agents/architecture-diagram" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-api-key" \
  -d '{
    "repo": {
      "repo_id": "myorg/monolith",
      "vector_repo_id": "monolith-vector",
      "branch_name": "main"
    },
    "files": [
      {
        "filename": "src/services/payment.py",
        "before_content": "# Monolithic service",
        "after_content": "# Microservice with external API"
      }
    ]
  }'
```

#### Test Generation Agent
```bash
curl -X POST "https://api.documind-core.com/v1/agents/test-generation" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-api-key" \
  -d '{
    "repo": {
      "repo_id": "myorg/validation",
      "vector_repo_id": "validation-vector",
      "branch_name": "main"
    },
    "files": [
      {
        "filename": "src/validators/user.py",
        "before_content": "# Basic validation",
        "after_content": "# Enhanced validation with email checking"
      }
    ]
  }'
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

## 🧪 Testing

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=. --cov-report=html

# Run specific test file
pytest tests/test_git_tools.py

# Run with verbose output
pytest -v
```

### Test Coverage

- **Minimum Coverage**: 80%
- **Critical Modules**: 90%+
- **New Code**: 90%+

### Test Structure

- **Unit Tests**: Test individual functions/methods
- **Integration Tests**: Test component interactions
- **End-to-End Tests**: Test complete workflows

### CI/CD Pipeline

The project includes a comprehensive CI/CD pipeline that runs:

- **Code Linting**: Black, Flake8, MyPy
- **Unit Tests**: pytest with coverage
- **Security Scanning**: Safety, Bandit
- **Documentation Validation**: Markdown linting, OpenAPI validation
- **Build Verification**: Package building and validation

## 🚀 Deployment

### Docker Deployment

```bash
# Build Docker image
docker build -t documind-core .

# Run container
docker run -e TOOLS_URL="https://your-tools-api-url" documind-core

# Docker Compose
docker-compose up -d
```

### Kubernetes Deployment

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: documind-core
spec:
  replicas: 3
  selector:
    matchLabels:
      app: documind-core
  template:
    metadata:
      labels:
        app: documind-core
    spec:
      containers:
      - name: documind-core
        image: documind-core:latest
        ports:
        - containerPort: 8000
        env:
        - name: TOOLS_URL
          value: "https://api.tools.com"
```

### Cloud Deployment

- **AWS**: ECS, EKS, Lambda
- **Google Cloud**: Cloud Run, GKE
- **Azure**: Container Instances, AKS
- **Heroku**: Container deployment

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

### Quick Start for Contributors

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Install development dependencies: `pip install -r requirements.txt`
4. Make your changes
5. Run tests: `pytest`
6. Commit your changes: `git commit -m 'feat: add amazing feature'`
7. Push to the branch: `git push origin feature/amazing-feature`
8. Open a Pull Request

### Development Guidelines

- Follow [Conventional Commits](https://www.conventionalcommits.org/)
- Maintain test coverage above 80%
- Update documentation for new features
- Follow PEP 8 style guidelines

## 🔒 Security

Please see [SECURITY.md](SECURITY.md) for security policies and vulnerability reporting.

### Security Features

- **Input Validation**: All inputs validated and sanitized
- **Output Sanitization**: Generated content sanitized
- **Authentication**: API key-based authentication
- **Encryption**: All communications encrypted

## 📝 Changelog

See [CHANGELOG.md](CHANGELOG.md) for detailed release notes and changes.

## 📚 Documentation

- **Architecture**: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
- **Usage Guide**: [docs/USAGE.md](docs/USAGE.md)
- **API Reference**: [openapi.yaml](openapi.yaml)
- **Contributing**: [CONTRIBUTING.md](CONTRIBUTING.md)

## 🆘 Support

- **Documentation**: Check the [docs/](docs/) directory
- **Issues**: Report bugs via [GitLab Issues](https://gitlab.com/aivolve1/documind-core/-/issues)
- **Discussions**: Join community discussions in [GitLab Discussions](https://gitlab.com/aivolve1/documind-core/-/discussions)
- **Security**: Report security issues via [SECURITY.md](SECURITY.md)

## 🗺️ Roadmap

- [ ] Support for additional documentation formats (Markdown, AsciiDoc)
- [ ] Integration with popular CI/CD platforms
- [ ] Webhook support for real-time updates
- [ ] Multi-language support for documentation generation
- [ ] Advanced diagram types (C4, PlantUML)
- [ ] Performance optimizations for large repositories
- [ ] Multi-model support (GPT, Claude, etc.)
- [ ] Advanced caching and optimization

## Authors and acknowledgment

- **Maintainers**: DocuMind Core Team
- **Contributors**: See [CONTRIBUTORS.md](CONTRIBUTORS.md)
- **Special Thanks**: 
  - Google ADK team for the powerful agent development framework
  - Mermaid.js community for excellent diagramming capabilities
  - OpenAPI/Swagger community for comprehensive API documentation standards

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

**DocuMind Core** - Intelligent documentation automation for modern software development.

*Built with ❤️ using Google's Agent Development Kit*