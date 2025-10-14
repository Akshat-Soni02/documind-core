# Contributing to DocuMind Core

Thank you for your interest in contributing to DocuMind Core! This document provides guidelines and instructions for contributing to the project.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Workflow](#development-workflow)
- [Pull Request Process](#pull-request-process)
- [Coding Standards](#coding-standards)
- [Testing Guidelines](#testing-guidelines)
- [Documentation](#documentation)
- [Release Process](#release-process)

## Code of Conduct

This project adheres to a code of conduct that ensures a welcoming environment for all contributors. By participating, you agree to uphold this code. Please report unacceptable behavior to the maintainers.

## Getting Started

### Prerequisites

- Python 3.9 or higher
- Git
- Access to a Git repository for testing agents
- Vector database setup (for semantic search functionality)

### Development Setup

1. **Fork and Clone**:
   ```bash
   git clone https://gitlab.com/aivolve1/documind-core.git
   cd documind-core
   ```

2. **Create Virtual Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   pip install -e .
   ```

4. **Install Development Dependencies**:
   ```bash
   pip install pytest pytest-cov black flake8 mypy pre-commit
   ```

5. **Set Up Pre-commit Hooks**:
   ```bash
   pre-commit install
   ```

6. **Configure Environment**:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

## Development Workflow

### Branching Model

We use a simplified Git Flow model:

- `main`: Production-ready code
- `develop`: Integration branch for features
- `feature/*`: Feature development branches
- `bugfix/*`: Bug fix branches
- `hotfix/*`: Critical production fixes

### Branch Naming Convention

- Features: `feature/description-of-feature`
- Bug fixes: `bugfix/description-of-bug`
- Hotfixes: `hotfix/description-of-hotfix`
- Documentation: `docs/description-of-docs`

### Commit Message Convention

We follow [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

**Types**:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples**:
```
feat(api-doc-agent): add support for OpenAPI 3.1
fix(vector-tools): handle empty search results gracefully
docs(readme): update installation instructions
test(git-tools): add unit tests for get_file_content
```

## Pull Request Process

### Before Submitting

1. **Create an Issue**: For significant changes, create an issue first to discuss the approach
2. **Create a Branch**: Create a feature branch from `develop`
3. **Make Changes**: Implement your changes following coding standards
4. **Add Tests**: Ensure adequate test coverage for new functionality
5. **Update Documentation**: Update relevant documentation
6. **Run Tests**: Ensure all tests pass locally

### PR Checklist

Before submitting a pull request, ensure:

- [ ] Code follows the project's coding standards
- [ ] All tests pass (`pytest`)
- [ ] Code is properly formatted (`black`)
- [ ] No linting errors (`flake8`)
- [ ] Type hints are correct (`mypy`)
- [ ] Documentation is updated
- [ ] Commit messages follow conventional commits
- [ ] PR description includes:
  - Summary of changes
  - Testing instructions
  - Screenshots (if applicable)
  - Related issues

### PR Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] Unit tests added/updated
- [ ] Integration tests added/updated
- [ ] Manual testing completed

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] No breaking changes (or documented)

## Related Issues
Closes #(issue number)
```

## Coding Standards

### Python Style Guide

- Follow [PEP 8](https://pep8.org/)
- Use type hints for all function parameters and return values
- Maximum line length: 88 characters (Black default)
- Use meaningful variable and function names

### Code Formatting

We use [Black](https://black.readthedocs.io/) for code formatting:

```bash
black .
```

### Linting

We use [flake8](https://flake8.pycqa.org/) for linting:

```bash
flake8 .
```

### Type Checking

We use [mypy](http://mypy-lang.org/) for static type checking:

```bash
mypy .
```

### Import Organization

Use the following import order:
1. Standard library imports
2. Related third-party imports
3. Local application/library imports

## Testing Guidelines

### Test Structure

- Unit tests: Test individual functions/methods
- Integration tests: Test component interactions
- End-to-end tests: Test complete workflows

### Test Naming

- Test files: `test_*.py`
- Test functions: `test_*`
- Test classes: `Test*`

### Example Test

```python
import pytest
from tools.git_tools import get_file_content

def test_get_file_content_success():
    """Test successful file content retrieval."""
    # Arrange
    repo_id = "test/repo"
    file_path = "README.md"
    branch_name = "main"
    
    # Act
    result = get_file_content(repo_id, file_path, branch_name)
    
    # Assert
    assert isinstance(result, str)
    assert len(result) > 0
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=.

# Run specific test file
pytest tests/test_git_tools.py

# Run with verbose output
pytest -v
```

### Coverage Requirements

- Minimum coverage: 80%
- Critical modules: 90%+
- New code: 90%+

## Documentation

### Code Documentation

- Use docstrings for all public functions, classes, and modules
- Follow [Google docstring format](https://google.github.io/styleguide/pyguide.html#38-comments-and-docstrings)
- Include type hints in docstrings

### Example Docstring

```python
def get_file_content(repo_id: str, file_path: str, branch_name: str) -> str:
    """Fetches the content of a single file from a Git repository.

    Args:
        repo_id: The identifier of the repository.
        file_path: The full path to the file within the repository.
        branch_name: The Git branch name.

    Returns:
        A string containing the content of the file, or an error message if the
        file could not be retrieved.

    Raises:
        ValueError: If any required parameter is None or empty.
    """
```

### API Documentation

- Update OpenAPI specifications when adding new endpoints
- Include example requests and responses
- Document error codes and messages

## Release Process

### Version Numbering

We follow [Semantic Versioning](https://semver.org/):

- `MAJOR`: Incompatible API changes
- `MINOR`: New functionality (backward compatible)
- `PATCH`: Bug fixes (backward compatible)

### Release Checklist

1. Update version in `setup.py`
2. Update `CHANGELOG.md`
3. Create release branch
4. Run full test suite
5. Create Git tag
6. Push to repository
7. Create GitHub release

### Changelog Format

```markdown
## [1.0.0] - 2024-01-15

### Added
- Initial release of DocuMind Core
- API Documentation Agent
- Architecture Diagram Agent
- Test Generation Agent

### Changed
- Updated dependencies

### Fixed
- Fixed issue with file content retrieval
```

## Getting Help

- **Documentation**: Check the README and inline documentation
- **Issues**: Search existing issues or create a new one
- **Discussions**: Use GitLab Discussions for questions
- **Code Review**: Request reviews from maintainers

## Recognition

Contributors will be recognized in:
- CONTRIBUTORS.md file
- Release notes
- Project documentation

Thank you for contributing to DocuMind Core! 🚀
