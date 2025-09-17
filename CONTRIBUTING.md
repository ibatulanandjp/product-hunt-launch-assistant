# Contributing to Product Hunt Launch Assistant

Thank you for your interest in contributing to the Product Hunt Launch Assistant! This document provides guidelines and information for contributors.

## 🤝 How to Contribute

### Reporting Bugs

- Use the [GitHub Issues](https://github.com/yourusername/product-hunt-launch-assistant/issues) page
- Include a clear description of the bug
- Provide steps to reproduce the issue
- Include your environment details (OS, Python version, etc.)

### Suggesting Features

- Use the [GitHub Discussions](https://github.com/yourusername/product-hunt-launch-assistant/discussions) page
- Clearly describe the feature and its benefits
- Consider the impact on existing functionality
- Provide use cases and examples

### Submitting Pull Requests

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Make your changes** following our coding standards
4. **Test your changes** thoroughly
5. **Commit your changes**: `git commit -m 'Add amazing feature'`
6. **Push to your branch**: `git push origin feature/amazing-feature`
7. **Open a Pull Request**

## 🛠️ Development Setup

### Prerequisites

- Python 3.10+
- AWS account with Bedrock access
- Git

### Setup Instructions

1. **Clone your fork:**
```bash
git clone https://github.com/ibatulanandjp/product-hunt-launch-assistant.git
cd product-hunt-launch-assistant
```

2. **Create a virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables:**
```bash
cp .env.example .env
# Edit .env with your AWS credentials
```

## 📝 Coding Standards

### Python Code Style

- Follow [PEP 8](https://pep8.org/) style guidelines
- Use type hints where appropriate
- Write docstrings for all functions and classes
- Keep functions small and focused

### Commit Messages

- Use clear, descriptive commit messages
- Start with a verb in imperative mood (e.g., "Add", "Fix", "Update")
- Reference issues when applicable: "Fix #123"

### Code Structure

- Keep related functionality together
- Use meaningful variable and function names
- Add comments for complex logic
- Follow the existing project structure

## 🧪 Testing

### Running Tests

```bash
# Run all tests
python -m pytest test/

# Run specific test file
python -m pytest test/test_agent.py

# Run with coverage
python -m pytest --cov=src test/
```

### Writing Tests

- Write tests for new functionality
- Aim for good test coverage
- Use descriptive test names
- Test both success and error cases

## 📚 Documentation

### Code Documentation

- Add docstrings to all public functions and classes
- Include parameter descriptions and return values
- Provide usage examples where helpful

### README Updates

- Update README.md for significant changes
- Keep installation instructions current
- Document new features and options

## 🚀 Release Process

1. **Version bumping**: Update version numbers in relevant files
2. **Changelog**: Update CHANGELOG.md with new features and fixes
3. **Testing**: Ensure all tests pass
4. **Documentation**: Update documentation as needed
5. **Tagging**: Create a git tag for the release

## 🐛 Bug Fixes

### Before Fixing

- Reproduce the bug locally
- Understand the root cause
- Consider edge cases and potential side effects

### During Fixing

- Make minimal changes to fix the issue
- Add tests to prevent regression
- Update documentation if needed

### After Fixing

- Test the fix thoroughly
- Update any related tests
- Document the fix in your PR description

## ✨ Feature Development

### Before Starting

- Discuss the feature in an issue or discussion
- Understand the requirements and scope
- Consider backward compatibility

### During Development

- Follow the existing code patterns
- Write comprehensive tests
- Update documentation
- Consider performance implications

### After Development

- Test the feature thoroughly
- Update README and other docs
- Consider deprecation of old features if applicable

## 📞 Getting Help

- **Questions**: Open a [GitHub Discussion](https://github.com/yourusername/product-hunt-launch-assistant/discussions)
- **Bugs**: Create a [GitHub Issue](https://github.com/yourusername/product-hunt-launch-assistant/issues)
- **Security**: Email security@example.com for security-related issues
