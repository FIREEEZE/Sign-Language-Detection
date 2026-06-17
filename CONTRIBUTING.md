# Contributing to Sign Language Detection Project

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to this project.

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on the code, not the person
- Help others learn and grow

## How to Contribute

### 1. Fork and Clone

```bash
git clone https://github.com/yourusername/sign-language-detection.git
cd sign-language-detection
```

### 2. Create a Branch

```bash
git checkout -b feature/your-feature-name
# or for bug fixes
git checkout -b bugfix/issue-description
```

Branch naming conventions:
- `feature/` - New features
- `bugfix/` - Bug fixes
- `docs/` - Documentation updates
- `refactor/` - Code refactoring

### 3. Make Changes

- Keep commits focused and atomic
- Write descriptive commit messages
- Follow the existing code style
- Add comments for complex logic

### 4. Testing

Before submitting:
- Test your changes thoroughly
- Run the model on sample data
- Verify no regressions occurred
- Test on both Windows and Linux if possible

### 5. Commit and Push

```bash
git add .
git commit -m "Descriptive commit message"
git push origin feature/your-feature-name
```

### 6. Create a Pull Request

- Provide a clear title and description
- Reference any related issues
- Describe the changes made
- Include testing details

## Pull Request Guidelines

- Keep PRs focused on a single feature/fix
- Provide context and motivation
- Add screenshots for UI changes
- Update documentation if needed
- Ensure all tests pass

## Reporting Bugs

When reporting bugs, include:
- Clear, descriptive title
- Steps to reproduce
- Expected behavior
- Actual behavior
- Environment details (Python version, TensorFlow version, OS)
- Error messages or logs

## Suggesting Features

For feature requests:
- Clear description of the feature
- Use cases and benefits
- Possible implementation approach
- Any potential drawbacks

## Code Style

- Follow PEP 8 guidelines
- Use meaningful variable names
- Add docstrings to functions
- Keep functions focused and small
- Use type hints where applicable

### Example:

```python
def predict_gesture(image_path: str, model_path: str) -> dict:
    """
    Predict gesture in an image using the trained model.
    
    Args:
        image_path: Path to the input image
        model_path: Path to the saved model
        
    Returns:
        Dictionary with predicted gesture and confidence score
    """
    pass
```

## Documentation

- Keep README.md updated
- Add docstrings to new functions
- Update comments when changing code
- Include usage examples

## Development Setup

```bash
# Create virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install development tools
pip install black flake8 pytest
```

## Questions?

- Open an issue for discussion
- Check existing issues first
- Be respectful and patient

Thank you for contributing!
