# Contributing to MayLang

Thank you for your interest in contributing to MayLang! 🎉

This document provides guidelines and instructions for contributing to the project.

---

## Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [Getting Started](#getting-started)
3. [Development Setup](#development-setup)
4. [How to Contribute](#how-to-contribute)
5. [Pull Request Process](#pull-request-process)
6. [Coding Standards](#coding-standards)
7. [Testing Guidelines](#testing-guidelines)
8. [Documentation](#documentation)

---

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inclusive environment for all contributors.

### Our Standards

**Positive behavior includes:**
- Using welcoming and inclusive language
- Being respectful of differing viewpoints
- Gracefully accepting constructive criticism
- Focusing on what is best for the community

**Unacceptable behavior includes:**
- Harassment, trolling, or insulting comments
- Personal or political attacks
- Publishing others' private information
- Any conduct that could reasonably be considered inappropriate

---

## Getting Started

### What Can I Contribute?

- **Code:** Core features, bug fixes, optimizations
- **Documentation:** Tutorials, examples, guides
- **Examples:** Real-world MayLang programs
- **Tests:** Unit tests, integration tests
- **Issues:** Bug reports, feature requests
- **Design:** UI/UX improvements
- **Community:** Answering questions, helping others

### Good First Issues

Look for issues tagged with:
- `good first issue` - Perfect for newcomers
- `help wanted` - We need your expertise
- `documentation` - Improve our docs
- `examples` - Add more examples

---

## Development Setup

### Prerequisites

- Python 3.11 or higher
- Git
- VS Code (recommended)
- OpenAI API key (for testing)

### Setup Instructions

1. **Fork and Clone**
```bash
# Fork the repo on GitHub, then:
git clone https://github.com/YOUR_USERNAME/maylang.git
cd maylang
```

2. **Install Dependencies**
```bash
# Install Poetry (if not installed)
curl -sSL https://install.python-poetry.org | python3 -

# Install project dependencies
poetry install

# Activate virtual environment
poetry shell
```

3. **Set Up Environment**
```bash
# Copy environment template
cp .env.example .env

# Edit .env and add your API keys
# OPENAI_API_KEY=your_key_here
```

4. **Run Tests**
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=maylang
```

5. **Try It Out**
```bash
# Run a sample program
maylang run examples/hello.my
```

### VS Code Setup

Recommended extensions:
- Python
- Pylance
- Black Formatter
- Ruff

Settings will be automatically loaded from `.vscode/settings.json`.

---

## How to Contribute

### Reporting Bugs

**Before submitting a bug report:**
1. Check existing issues to avoid duplicates
2. Try the latest version
3. Gather information about your environment

**Bug Report Template:**
```markdown
**Description:**
Clear description of the bug

**To Reproduce:**
1. Step 1
2. Step 2
3. See error

**Expected Behavior:**
What should happen

**Environment:**
- MayLang version:
- Python version:
- OS:
- AI Provider:

**Additional Context:**
Logs, screenshots, etc.
```

### Suggesting Features

**Feature Request Template:**
```markdown
**Problem:**
What problem does this solve?

**Proposed Solution:**
How should it work?

**Alternatives:**
Other approaches considered

**Example:**
Show example usage

**Implementation Ideas:**
How might this be built?
```

### Contributing Code

1. **Find or Create an Issue**
   - Comment that you're working on it
   - Discuss approach if it's complex

2. **Create a Branch**
```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/bug-description
```

3. **Make Changes**
   - Follow coding standards
   - Add tests
   - Update documentation

4. **Commit Changes**
```bash
# Use conventional commits
git commit -m "feat: add support for async functions"
git commit -m "fix: resolve parser issue with nested loops"
git commit -m "docs: update API reference"
```

**Commit Types:**
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation
- `test:` Tests
- `refactor:` Code refactoring
- `perf:` Performance improvement
- `chore:` Maintenance tasks

5. **Push and Create PR**
```bash
git push origin your-branch-name
# Then create PR on GitHub
```

---

## Pull Request Process

### PR Checklist

Before submitting:
- [ ] Tests pass locally (`pytest`)
- [ ] Code follows style guide (`black`, `ruff`)
- [ ] Type hints added (`mypy`)
- [ ] Documentation updated
- [ ] Examples added (if applicable)
- [ ] CHANGELOG.md updated
- [ ] No merge conflicts

### PR Template

```markdown
## Description
Brief description of changes

## Related Issue
Fixes #123

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
How was this tested?

## Screenshots (if applicable)

## Checklist
- [ ] Tests pass
- [ ] Code follows style guide
- [ ] Documentation updated
```

### Review Process

1. **Automated Checks**
   - Tests must pass
   - Linters must pass
   - Coverage must not decrease

2. **Code Review**
   - At least one maintainer approval required
   - Address feedback promptly
   - Be open to suggestions

3. **Merge**
   - Squash and merge for features
   - Rebase for bug fixes
   - Maintainers will merge when ready

---

## Coding Standards

### Python Style

**Follow PEP 8 with these tools:**
```bash
# Format code
black .

# Lint code
ruff check .

# Type checking
mypy src/
```

### Code Structure

```python
"""Module docstring explaining purpose."""

from typing import Optional, List
import standard_library
import third_party
import maylang_modules


class ExampleClass:
    """Class docstring with examples.
    
    Example:
        >>> obj = ExampleClass()
        >>> obj.method()
    """
    
    def __init__(self, param: str) -> None:
        """Initialize with clear parameter descriptions."""
        self.param = param
    
    def public_method(self, arg: int) -> str:
        """Public method with type hints and docstring."""
        return self._private_method(arg)
    
    def _private_method(self, arg: int) -> str:
        """Private methods prefixed with underscore."""
        return f"{self.param}: {arg}"
```

### Naming Conventions

- **Variables:** `snake_case`
- **Functions:** `snake_case`
- **Classes:** `PascalCase`
- **Constants:** `UPPER_SNAKE_CASE`
- **Private:** `_leading_underscore`

### Documentation

Every public function/class needs:
```python
def calculate_discount(cart_total: float, user_type: str) -> float:
    """Calculate discount based on cart total and user type.
    
    Args:
        cart_total: Total value of items in cart
        user_type: Type of user ('regular' or 'premium')
    
    Returns:
        Discount amount in dollars
    
    Raises:
        ValueError: If cart_total is negative
        
    Example:
        >>> calculate_discount(100.0, 'premium')
        20.0
    """
```

---

## Testing Guidelines

### Test Structure

```python
# tests/test_parser.py
import pytest
from maylang.parser import Parser


class TestParser:
    """Test suite for Parser class."""
    
    def test_simple_statement(self):
        """Test parsing a simple statement."""
        source = "Print 'Hello'"
        parser = Parser()
        ast = parser.parse(source)
        
        assert ast is not None
        assert len(ast.nodes) == 1
    
    def test_invalid_syntax(self):
        """Test error handling for invalid syntax."""
        source = "Invalid syntax here"
        parser = Parser()
        
        with pytest.raises(SyntaxError):
            parser.parse(source)
    
    @pytest.mark.parametrize("input,expected", [
        ("When x is 5", 5),
        ("When x is 10", 10),
    ])
    def test_parametrized(self, input, expected):
        """Test with multiple inputs."""
        result = parse_assignment(input)
        assert result == expected
```

### Running Tests

```bash
# Run all tests
pytest

# Run specific file
pytest tests/test_parser.py

# Run specific test
pytest tests/test_parser.py::TestParser::test_simple_statement

# Run with coverage
pytest --cov=maylang --cov-report=html

# Run only fast tests
pytest -m "not slow"
```

### Test Coverage

- Aim for 90%+ coverage
- All new features must have tests
- Bug fixes must include regression tests

---

## Documentation

### Types of Documentation

1. **Code Documentation**
   - Docstrings for all public APIs
   - Inline comments for complex logic

2. **User Documentation**
   - Tutorials in `docs/TUTORIAL.md`
   - Examples in `docs/EXAMPLES.md`
   - API reference in `docs/API_REFERENCE.md`

3. **Developer Documentation**
   - Architecture in `docs/ARCHITECTURE.md`
   - This contributing guide

### Writing Documentation

**Good documentation is:**
- Clear and concise
- Example-driven
- Up-to-date
- Beginner-friendly

**Example:**
```markdown
## How to Use Loops

Loops let you repeat actions. Use natural language:

```maylang
For each user in users:
    Send welcome email to user
```

This will:
1. Go through each user
2. Send them an email
3. Continue to the next one
```
```

---

## Community

### Getting Help

- **Discord:** [Join our server](https://discord.gg/maylang)
- **Discussions:** [GitHub Discussions](https://github.com/maylang/maylang/discussions)
- **Email:** dev@maylang.dev

### Recognition

Contributors are recognized in:
- `CONTRIBUTORS.md` file
- Release notes
- Annual contributor spotlight

---

## Questions?

Don't hesitate to ask! We're here to help:
- Open a discussion on GitHub
- Ask in Discord
- Email us

**Thank you for contributing to MayLang!** 🚀
