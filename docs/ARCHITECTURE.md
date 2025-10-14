# DocuMind Core Architecture

This document provides a comprehensive overview of the DocuMind Core architecture, including system design, component relationships, and data flow.

## Table of Contents

- [System Overview](#system-overview)
- [Architecture Diagram](#architecture-diagram)
- [Core Components](#core-components)
- [Agent Architecture](#agent-architecture)
- [Tool System](#tool-system)
- [Data Flow](#data-flow)
- [Integration Points](#integration-points)
- [Scalability Considerations](#scalability-considerations)
- [Security Architecture](#security-architecture)

## System Overview

DocuMind Core is built on a modular, agent-based architecture that leverages Google's Agent Development Kit (ADK) to provide intelligent documentation automation. The system is designed to be:

- **Modular**: Each agent is independently deployable and maintainable
- **Extensible**: New agents can be added without affecting existing ones
- **Scalable**: Components can be scaled independently based on demand
- **Maintainable**: Clear separation of concerns and well-defined interfaces

## Architecture Diagram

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
    
    subgraph "Infrastructure"
        CONFIG[Configuration]
        LOGGING[Logging]
        MONITORING[Monitoring]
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
    
    CONFIG --> API_AGENT
    CONFIG --> ARCH_AGENT
    CONFIG --> TEST_AGENT
    
    LOGGING --> API_AGENT
    LOGGING --> ARCH_AGENT
    LOGGING --> TEST_AGENT
    
    MONITORING --> API_AGENT
    MONITORING --> ARCH_AGENT
    MONITORING --> TEST_AGENT
```

## Core Components

### 1. Agent Layer

The agent layer consists of specialized AI agents, each designed for specific documentation tasks:

#### API Documentation Agent
- **Purpose**: Maintains Swagger/OpenAPI specifications
- **Input**: Code changes, repository information
- **Output**: Unified diffs for OpenAPI files
- **Model**: Gemini 2.5 Flash Lite
- **Tools**: Git tools, Vector tools

#### Architecture Diagram Agent
- **Purpose**: Generates and maintains Mermaid.js diagrams
- **Input**: Code changes, repository information
- **Output**: Unified diffs for Mermaid files
- **Model**: Gemini 2.5 Flash Lite
- **Tools**: Git tools, Vector tools

#### Test Generation Agent
- **Purpose**: Creates and updates test suites
- **Input**: Code changes, repository information
- **Output**: Unified diffs for test files
- **Model**: Gemini 2.5 Flash Lite
- **Tools**: Git tools, Vector tools

### 2. Tool Layer

The tool layer provides reusable utilities for common operations:

#### Git Tools
- `get_file_content()`: Retrieves file contents from Git repositories
- `get_dir_content()`: Lists directory contents
- `get_repo_tree()`: Gets complete repository structure

#### Vector Tools
- `semantic_search()`: Performs semantic search across codebases
- Uses vector embeddings for code similarity detection

### 3. External Services

#### Google ADK Integration
- Provides the agent framework and orchestration
- Handles model interactions and tool calling
- Manages agent lifecycle and configuration

#### Gemini 2.5 Flash Lite
- Large language model for code analysis and generation
- Temperature: 0.9 for creative output
- Thinking budget: 1024 tokens

## Agent Architecture

Each agent follows a consistent architecture pattern:

```mermaid
graph TD
    INPUT[Input Schema] --> VALIDATION[Input Validation]
    VALIDATION --> PLANNER[ADK Planner]
    PLANNER --> TOOLS[Tool Execution]
    TOOLS --> MODEL[Gemini Model]
    MODEL --> OUTPUT[Output Schema]
    OUTPUT --> DIFF[Unified Diff Generation]
    
    subgraph "Tool Execution"
        GIT[Git Operations]
        VECTOR[Vector Search]
    end
    
    TOOLS --> GIT
    TOOLS --> VECTOR
```

### Agent Components

1. **Input Schema**: Pydantic models for input validation
2. **Output Schema**: Pydantic models for output validation
3. **Planner**: ADK's BuiltInPlanner for task orchestration
4. **Tools**: Reusable utilities for repository operations
5. **Model**: Gemini 2.5 Flash Lite for code analysis
6. **Diff Generator**: Creates unified diffs for file updates

## Tool System

The tool system provides a standardized interface for external operations:

### Git Tools Interface

```python
def get_file_content(repo_id: str, file_path: str, branch_name: str) -> str:
    """Fetches file content from Git repository."""
    
def get_dir_content(repo_id: str, dir_path: str, branch_name: str) -> str:
    """Fetches directory contents from Git repository."""
    
def get_repo_tree(repo_id: str, branch_name: str) -> str:
    """Fetches complete repository tree structure."""
```

### Vector Tools Interface

```python
def semantic_search(vector_repo_id: str, query: str) -> str:
    """Performs semantic search across codebase."""
```

## Data Flow

### 1. Request Processing

```mermaid
sequenceDiagram
    participant Client
    participant API
    participant Agent
    participant Tools
    participant External
    
    Client->>API: Submit request
    API->>Agent: Validate input
    Agent->>Tools: Execute git operations
    Tools->>External: Fetch repository data
    External-->>Tools: Return data
    Tools-->>Agent: Return results
    Agent->>Tools: Execute vector search
    Tools->>External: Query vector database
    External-->>Tools: Return results
    Tools-->>Agent: Return results
    Agent->>External: Generate content with Gemini
    External-->>Agent: Return generated content
    Agent->>API: Return unified diffs
    API-->>Client: Return response
```

### 2. Agent Execution Flow

1. **Input Validation**: Validate input schema using Pydantic
2. **Repository Analysis**: Use Git tools to understand codebase structure
3. **Semantic Analysis**: Use vector tools to find related code
4. **Content Generation**: Use Gemini model to generate documentation
5. **Diff Creation**: Generate unified diffs for file updates
6. **Output Validation**: Validate output schema

## Integration Points

### 1. Git Repository Integration

- **Protocol**: HTTPS/SSH
- **Authentication**: Token-based or SSH key
- **Operations**: Read-only operations for analysis
- **Rate Limiting**: Respects provider rate limits

### 2. Vector Database Integration

- **Protocol**: HTTP/HTTPS
- **Authentication**: API key or token
- **Operations**: Semantic search queries
- **Caching**: Results cached for performance

### 3. Google ADK Integration

- **Protocol**: gRPC/HTTP
- **Authentication**: Service account or API key
- **Operations**: Model inference and tool calling
- **Monitoring**: Built-in metrics and logging

## Scalability Considerations

### Horizontal Scaling

- **Agent Instances**: Multiple instances of each agent type
- **Load Balancing**: Distribute requests across instances
- **Stateless Design**: Agents maintain no persistent state

### Vertical Scaling

- **Resource Allocation**: Adjust CPU/memory based on demand
- **Model Optimization**: Use appropriate model sizes
- **Caching**: Cache frequently accessed data

### Performance Optimization

- **Async Operations**: Non-blocking I/O for external calls
- **Connection Pooling**: Reuse connections to external services
- **Batch Processing**: Process multiple requests together

## Security Architecture

### 1. Authentication & Authorization

- **API Keys**: For external service authentication
- **Token-based**: For Git repository access
- **Role-based Access**: Different permission levels

### 2. Data Protection

- **Encryption**: Data encrypted in transit and at rest
- **Input Validation**: All inputs validated and sanitized
- **Output Sanitization**: Generated content sanitized

### 3. Network Security

- **TLS/SSL**: All communications encrypted
- **Firewall Rules**: Restrict network access
- **VPN Support**: For sensitive environments

### 4. Monitoring & Auditing

- **Logging**: Comprehensive audit logs
- **Monitoring**: Real-time system monitoring
- **Alerting**: Automated security alerts

## Deployment Architecture

### 1. Container Deployment

```mermaid
graph TB
    subgraph "Kubernetes Cluster"
        subgraph "Agent Pods"
            API_POD[API Agent Pod]
            ARCH_POD[Arch Agent Pod]
            TEST_POD[Test Agent Pod]
        end
        
        subgraph "Service Layer"
            API_SVC[API Service]
            AGENT_SVC[Agent Service]
        end
        
        subgraph "Storage"
            CONFIG_CM[ConfigMap]
            SECRET[Secret]
        end
    end
    
    API_SVC --> API_POD
    API_SVC --> ARCH_POD
    API_SVC --> TEST_POD
    
    CONFIG_CM --> API_POD
    CONFIG_CM --> ARCH_POD
    CONFIG_CM --> TEST_POD
    
    SECRET --> API_POD
    SECRET --> ARCH_POD
    SECRET --> TEST_POD
```

### 2. Microservices Architecture

- **API Gateway**: Single entry point for all requests
- **Service Discovery**: Automatic service registration
- **Circuit Breakers**: Fault tolerance and resilience
- **Health Checks**: Continuous health monitoring

## Future Architecture Considerations

### 1. Multi-Model Support

- **Model Abstraction**: Support for different LLM providers
- **Model Selection**: Choose appropriate model for task
- **Fallback Mechanisms**: Graceful degradation

### 2. Advanced Caching

- **Distributed Cache**: Redis or Memcached
- **Cache Invalidation**: Smart cache management
- **Cache Warming**: Preload frequently accessed data

### 3. Event-Driven Architecture

- **Event Streaming**: Kafka or similar
- **Event Sourcing**: Track all changes
- **CQRS**: Command Query Responsibility Segregation

---

This architecture document provides a foundation for understanding and extending DocuMind Core. For implementation details, refer to the individual component documentation and code examples.
