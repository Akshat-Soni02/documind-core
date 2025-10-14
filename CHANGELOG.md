# Changelog

All notable changes to DocuMind Core will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial release of DocuMind Core
- API Documentation Agent for Swagger/OpenAPI maintenance
- Architecture Diagram Agent for Mermaid.js diagram generation
- Test Generation Agent for automated test suite updates
- Git tools for repository operations
- Vector tools for semantic code search
- Comprehensive documentation and examples

### Changed
- N/A

### Deprecated
- N/A

### Removed
- N/A

### Fixed
- N/A

### Security
- N/A

---

## [0.1.0] - 2024-01-15

### Added
- Initial release of DocuMind Core
- API Documentation Agent with OpenAPI/Swagger support
- Architecture Diagram Agent with Mermaid.js support
- Test Generation Agent with multi-framework support
- Git integration tools (get_file_content, get_dir_content, get_repo_tree)
- Vector search tools for semantic code analysis
- Google ADK integration with Gemini 2.5 Flash Lite
- Comprehensive documentation and examples
- OpenAPI 3.0 specification
- CI/CD pipeline with testing, linting, and security scanning
- Contributing guidelines and security policy
- GitHub issue and PR templates

### Technical Details
- **Python Version**: 3.9+
- **Dependencies**: google-adk, requests, setuptools
- **Model**: Gemini 2.5 Flash Lite
- **Temperature**: 0.9
- **Thinking Budget**: 1024 tokens

---

## Release Notes Template

### Version [X.Y.Z] - YYYY-MM-DD

#### Added
- New features and functionality
- New agents or tools
- New API endpoints
- New configuration options

#### Changed
- Changes to existing functionality
- API changes (backward compatible)
- Configuration changes
- Performance improvements

#### Deprecated
- Features marked for removal in future versions
- Deprecated API endpoints
- Deprecated configuration options

#### Removed
- Removed features
- Breaking changes
- Removed API endpoints

#### Fixed
- Bug fixes
- Security fixes
- Performance fixes

#### Security
- Security improvements
- Vulnerability fixes
- Security policy updates

---

## How to Update This Changelog

1. **For each release**:
   - Add a new `[X.Y.Z]` section at the top
   - Include the release date
   - Categorize changes under appropriate headings
   - Use bullet points for individual changes

2. **For unreleased changes**:
   - Add changes to the `[Unreleased]` section
   - Move to version section when releasing

3. **Change categories**:
   - **Added**: New features
   - **Changed**: Changes to existing functionality
   - **Deprecated**: Soon-to-be removed features
   - **Removed**: Removed features
   - **Fixed**: Bug fixes
   - **Security**: Security improvements

4. **Format**:
   - Use present tense ("Add feature" not "Added feature")
   - Use imperative mood ("Fix bug" not "Fixed bug")
   - Include issue/PR numbers when relevant
   - Group related changes together

## Examples

### Good Changelog Entry
```markdown
## [1.2.0] - 2024-02-15

### Added
- Support for OpenAPI 3.1 specifications
- New `validate_schema` method in API Documentation Agent
- Integration with GitHub Actions for automated documentation updates

### Changed
- Updated default temperature from 0.7 to 0.9 for better creativity
- Improved error handling in vector search tools
- Enhanced Mermaid diagram generation with better layout algorithms

### Fixed
- Fixed issue where large files caused memory errors (#123)
- Resolved authentication timeout issues with external APIs (#124)
- Corrected OpenAPI schema validation for nested objects (#125)

### Security
- Updated dependencies to address CVE-2024-1234
- Implemented input sanitization for file path parameters
```

### Bad Changelog Entry
```markdown
## [1.2.0] - 2024-02-15

- Added stuff
- Fixed things
- Changed other things
```

## Links

- [Keep a Changelog](https://keepachangelog.com/)
- [Semantic Versioning](https://semver.org/)
- [Conventional Commits](https://www.conventionalcommits.org/)
