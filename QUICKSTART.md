# Quick Start Guide - MayLang Development

Welcome to MayLang development! This guide will get you up and running in 10 minutes.

---

## Prerequisites

- **macOS** (you're already on it! ✅)
- **Python 3.11+** - Check: `python3 --version`
- **Git** - Check: `git --version`
- **Internet connection** - For installing dependencies

---

## 5-Minute Setup

### Step 1: Install Poetry (Package Manager)

```bash
curl -sSL https://install.python-poetry.org | python3 -
```

Add Poetry to your PATH (add to `~/.zshrc`):
```bash
export PATH="$HOME/.local/bin:$PATH"
```

Reload shell:
```bash
source ~/.zshrc
```

Verify installation:
```bash
poetry --version
```

### Step 2: Install Project Dependencies

```bash
cd /Users/mayankkatulkar/Desktop/Maylang
poetry install
```

This will:
- Create a virtual environment
- Install all Python dependencies
- Set up development tools

### Step 3: Activate Virtual Environment

```bash
poetry shell
```

You should see `(maylang-py3.11)` in your prompt.

### Step 4: Set Up Environment Variables

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:
```bash
OPENAI_API_KEY=sk-your-key-here
```

**Don't have an API key?** Get one at https://platform.openai.com/api-keys

### Step 5: Verify Installation

```bash
# Test that maylang CLI is available
maylang --version

# Should output: maylang, version 0.1.0
```

---

## Running the Project

### Try the CLI (Current State)

```bash
# These commands show the CLI framework is working
maylang --help
maylang run examples/hello_world.my   # Not yet implemented
maylang build examples/hello_world.my # Not yet implemented
```

You'll see "not yet implemented" messages - that's expected! We're building these features now.

---

## Development Workflow

### 1. Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=maylang

# Run specific test file
pytest tests/unit/test_parser.py

# Run tests in watch mode (helpful during development)
pytest-watch
```

### 2. Code Formatting

```bash
# Format code with Black
black src/

# Check formatting without changing
black --check src/

# Lint with Ruff
ruff check src/

# Auto-fix linting issues
ruff check --fix src/
```

### 3. Type Checking

```bash
# Check types with MyPy
mypy src/maylang
```

### 4. Pre-commit Hooks (Recommended)

```bash
# Install pre-commit hooks
pre-commit install

# Run manually
pre-commit run --all-files
```

This will automatically format and check your code before each commit!

---

## Project Structure Quick Reference

```
maylang/
├── src/maylang/          # Source code - YOUR MAIN WORKSPACE
│   ├── parser/           # 🎯 START HERE: Lexer, Parser, AST
│   ├── ai/               # AI engine for code generation
│   ├── codegen/          # Python code generator
│   ├── cli/              # Command-line interface
│   └── ...
│
├── tests/                # All tests
│   ├── unit/             # Unit tests
│   └── integration/      # Integration tests
│
├── examples/             # Example .my programs
│   ├── hello_world.my
│   ├── algorithms/
│   └── web_api/
│
└── docs/                 # Documentation
    ├── SRS.md            # Requirements
    ├── ARCHITECTURE.md   # System design
    └── LANGUAGE_REFERENCE.md
```

---

## First Development Task

### Goal: Implement the Lexer

**File to create:** `src/maylang/parser/lexer.py`

**What it should do:**
1. Take MayLang source code as input
2. Break it into tokens (keywords, identifiers, operators)
3. Return a list of tokens

**Example:**
```python
# Input
source = "When calculating sum of numbers:"

# Output
tokens = [
    Token(type=WHEN, value="When"),
    Token(type=IDENTIFIER, value="calculating"),
    Token(type=IDENTIFIER, value="sum"),
    Token(type=OF, value="of"),
    Token(type=IDENTIFIER, value="numbers"),
    Token(type=COLON, value=":"),
]
```

**Starter Template:**

```python
# src/maylang/parser/lexer.py

from enum import Enum, auto
from dataclasses import dataclass
from typing import List

class TokenType(Enum):
    # Keywords
    WHEN = auto()
    IF = auto()
    OTHERWISE = auto()
    FOR = auto()
    WHILE = auto()
    RETURN = auto()
    
    # Identifiers and literals
    IDENTIFIER = auto()
    NUMBER = auto()
    STRING = auto()
    
    # Operators
    COLON = auto()
    COMMA = auto()
    
    # Special
    NEWLINE = auto()
    INDENT = auto()
    DEDENT = auto()
    EOF = auto()

@dataclass
class Token:
    type: TokenType
    value: str
    line: int
    column: int

class Lexer:
    def __init__(self, source: str):
        self.source = source
        self.position = 0
        self.line = 1
        self.column = 1
    
    def tokenize(self) -> List[Token]:
        """Tokenize the source code."""
        tokens = []
        # TODO: Implement tokenization logic
        return tokens

# TODO: Add tests in tests/unit/test_lexer.py
```

**Next Steps After Lexer:**
1. Parser (`parser.py`)
2. AST Builder (`ast_builder.py`)
3. AI Integration (`ai/engine.py`)
4. Code Generator (`codegen/python_emitter.py`)

---

## Useful Commands

### Development

```bash
# Format and check code
black src/ && ruff check src/ && mypy src/

# Run tests
pytest -v

# Interactive Python shell with project loaded
poetry run ipython
>>> from maylang.parser import Lexer
>>> lexer = Lexer("When starting:")
>>> lexer.tokenize()
```

### Git Workflow

```bash
# Create feature branch
git checkout -b feature/lexer-implementation

# Make changes, then:
git add .
git commit -m "feat: implement basic lexer"

# Push to GitHub
git push origin feature/lexer-implementation
```

### Documentation

```bash
# Serve docs locally (once we set up MkDocs)
mkdocs serve
```

---

## Getting Help

### Documentation
- Read the [SRS](docs/SRS.md) for requirements
- Check [ARCHITECTURE](docs/ARCHITECTURE.md) for design
- See [LANGUAGE_REFERENCE](docs/LANGUAGE_REFERENCE.md) for syntax

### Community (Coming Soon)
- GitHub Issues - Bug reports and questions
- GitHub Discussions - Ideas and proposals
- Discord - Real-time chat

### Learning Resources
- [Crafting Interpreters](https://craftinginterpreters.com/) - Great book on building languages
- [Python AST Module](https://docs.python.org/3/library/ast.html) - For understanding ASTs
- [OpenAI API Docs](https://platform.openai.com/docs) - AI integration

---

## Common Issues

### "Poetry not found"
```bash
# Make sure Poetry bin is in PATH
export PATH="$HOME/.local/bin:$PATH"
source ~/.zshrc
```

### "Python version not found"
```bash
# Install Python 3.11 via Homebrew
brew install python@3.11

# Tell Poetry to use it
poetry env use python3.11
```

### "Import errors in VS Code"
```bash
# Select the Poetry virtual environment as Python interpreter
# CMD+Shift+P > "Python: Select Interpreter"
# Choose the one that says "(maylang-...)"
```

### "Tests not running"
```bash
# Make sure you're in the virtual environment
poetry shell

# Install in development mode
poetry install
```

---

## Success Checklist

After setup, you should be able to:

- [ ] Run `poetry --version`
- [ ] Run `poetry shell` and see virtual environment active
- [ ] Run `maylang --version` and see version number
- [ ] Run `pytest` and see "no tests ran" (we'll add tests soon!)
- [ ] Run `black --check src/` without errors
- [ ] Open VS Code and see no import errors in `src/maylang/`

---

## What's Next?

1. **Read** the [PROJECT_KICKOFF.md](PROJECT_KICKOFF.md) for complete overview
2. **Study** the [ARCHITECTURE.md](docs/ARCHITECTURE.md) to understand design
3. **Check** [TODO.md](TODO.md) for current sprint tasks
4. **Start** implementing the lexer in `src/maylang/parser/lexer.py`

---

## Development Philosophy

Remember the MayLang principles while coding:

1. **Clarity over Cleverness** - Code should be obvious
2. **Test Everything** - Write tests as you go
3. **Document As You Build** - Update docs with code
4. **Think in Narratives** - Keep the natural language flow in mind
5. **Iterate Quickly** - Get it working, then make it better

---

## Ready to Code? 🚀

```bash
cd /Users/mayankkatulkar/Desktop/Maylang
poetry shell
code .  # Open in VS Code

# Start editing:
# src/maylang/parser/lexer.py
```

**Let's build something revolutionary!**

---

*Having issues? Check [CONTRIBUTING.md](CONTRIBUTING.md) or open an issue on GitHub.*
