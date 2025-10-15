# 🚀 MayLang - Natural Narrative Programming Language

> **Write code the way you think. Ship faster. Never accumulate tech debt.**

MayLang is a revolutionary programming language that lets you write code in natural English. Behind the scenes, AI transpiles your human-readable logic into executable Python code. It's designed to solve the fundamental problem of tech debt by keeping code as readable as documentation.

```maylang
# This is actual MayLang code!
Create a function called greet that:
    Takes a name
    Print "Hello," with name with "!"

When the program runs:
    Call greet with "World"
```

## ✨ Features

- 📝 **Natural Language Syntax** - Write code like you're explaining it to a colleague
- 🤖 **AI-Powered Transpilation** - Converts natural language to clean Python code
- 🏗️ **Architecture-First** - Build full-stack apps, APIs, and solve algorithms
- 🔄 **Zero Tech Debt** - Code that reads like documentation never goes stale
- 🎯 **Multiple Use Cases** - From LeetCode problems to production web apps
- ⚡ **Fast Development** - Write complex logic without syntax overhead

## 🎯 Vision

MayLang addresses the core problems in modern software development:

1. **Code becomes unreadable** → MayLang is self-documenting
2. **Breaking changes cascade** → AI regenerates compatible code
3. **Onboarding takes weeks** → Read .my files like architecture docs
4. **Context switching** → Code IS the documentation

## 📦 Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/maylang.git
cd maylang

# Install dependencies (optional for AI features)
pip install openai anthropic  # For AI transpilation

# Run tests
python scripts/test_implementation.py
```

## 🚀 Quick Start

### Hello World

```maylang
# examples/hello_world.my
When starting the program:
    Print "Hello, World!"
    Print "Welcome to MayLang!"
```

Run it:
```bash
python -m maylang run examples/hello_world.my
```

### Solve LeetCode Problems

```maylang
# examples/leetcode/two_sum.my
Create a function called two_sum that:
    Takes a list of numbers called nums
    Takes a target number
    
    Create an empty dictionary called seen
    
    For each index and number in nums:
        Calculate the complement by subtracting number from target
        
        If complement exists in seen:
            Return a list with seen[complement] and index
        
        Store the number in seen with its index as the value
    
    Return an empty list
```

### Build a REST API

```maylang
# examples/web_api/simple_api.my
Create a database model called User with:
    - id as an auto-incrementing primary key
    - name as a required string
    - email as a unique required string
    - created_at as an automatic timestamp

Create an API endpoint at GET /api/users that:
    Fetch all users from the database
    Return them as JSON

Create an API endpoint at POST /api/users that:
    Get name and email from the request body
    Validate the email format
    Create a new user
    Return the created user with status 201

Start the API server on port 3000
```

### Full-Stack E-Commerce App

See `examples/fullstack/ecommerce_app.my` for a complete e-commerce application with:
- Database models (User, Product, Order, OrderItem)
- RESTful API endpoints
- Frontend pages (Home, Products, Cart, Checkout)
- Business logic (shipping, tax calculations)
- Authentication & authorization

## 🎓 Examples

| Example | Description | File |
|---------|-------------|------|
| Hello World | Basic program | `examples/hello_world.my` |
| Fibonacci | Algorithm implementation | `examples/algorithms/fibonacci.my` |
| Two Sum | LeetCode problem | `examples/leetcode/two_sum.my` |
| REST API | User management API | `examples/web_api/simple_api.my` |
| E-Commerce | Full-stack application | `examples/fullstack/ecommerce_app.my` |

## 🛠️ CLI Commands

```bash
# Run a MayLang file
maylang run <file.my>

# Compile to Python
maylang compile <file.my> -o output.py

# Use AI transpiler (requires API key)
maylang run --ai <file.my>

# Show generated code
maylang show <file.my>

# Initialize new project
maylang init my-project --template web-api
```

## 🏗️ Project Structure

```
maylang/
├── src/maylang/
│   ├── parser/          # Natural language parser
│   ├── ai/              # AI transpilation engine
│   ├── codegen/         # Python code generator
│   ├── cli/             # Command-line interface
│   └── runtime/         # Runtime execution
├── examples/            # Example MayLang programs
├── docs/                # Documentation
├── tests/               # Test suite
└── vscode-extension/    # VS Code support
```

## 🧪 Testing

```bash
# Run all tests
python scripts/test_implementation.py

# Test output
**********************************************************************
*                    MAYLANG TEST SUITE                     *
**********************************************************************
✓ PASS     test_hello_world
✓ PASS     test_fibonacci
✓ PASS     test_variables
✓ PASS     test_loops
✓ PASS     test_ai_engine
✓ PASS     test_file_parsing
----------------------------------------------------------------------
Total: 6 | Passed: 6 | Failed: 0
```

## 🤖 AI Integration

MayLang supports multiple AI providers:

```bash
# OpenAI (GPT-4)
export OPENAI_API_KEY=your_key
maylang run --ai --provider openai examples/api.my

# Anthropic (Claude)
export ANTHROPIC_API_KEY=your_key
maylang run --ai --provider anthropic examples/api.my

# Local (Ollama)
maylang run --ai --provider local examples/api.my
```

## 📚 Documentation

- [Architecture](docs/ARCHITECTURE.md) - System design and components
- [Language Reference](docs/LANGUAGE_REFERENCE.md) - Syntax and patterns
- [Examples](docs/EXAMPLES.md) - Detailed examples and tutorials
- [Roadmap](docs/ROADMAP.md) - Development timeline
- [SRS](docs/SRS.md) - Software Requirements Specification

## 🎯 Use Cases

### 1. LeetCode & Algorithms
Write algorithm solutions in plain English:
```maylang
Create a function called binary_search that:
    Takes a sorted list and a target
    Find the target using binary search
    Return the index or -1 if not found
```

### 2. Web APIs
Build REST APIs without boilerplate:
```maylang
Create an endpoint at POST /api/login that:
    Validate credentials
    Generate JWT token
    Return token and user data
```

### 3. Full-Stack Apps
Entire applications in natural language:
```maylang
Create a User model with email and password
Create a dashboard page showing user stats
Set up authentication middleware
```

### 4. Data Processing
ETL pipelines in English:
```maylang
Read CSV file from data/users.csv
Filter rows where age is greater than 18
Transform email to lowercase
Save to database
```

## 🌟 Why MayLang?

**Traditional Code:**
```python
def calculate_discount(cart_total: float) -> float:
    """Calculate discount based on cart total."""
    if cart_total > 100:
        return cart_total * 0.1
    return cart_total * 0.05
```

**MayLang Code:**
```maylang
Create a function called calculate_discount that:
    Takes a cart total
    If total is greater than 100:
        Return 10 percent discount
    Otherwise:
        Return 5 percent discount
```

The MayLang version is:
- ✅ More readable
- ✅ Self-documenting
- ✅ Easier to modify
- ✅ Accessible to non-programmers
- ✅ Never accumulates tech debt

## 🛣️ Roadmap

- **Phase 1 (Q4 2025)** - Core parser and Python transpiler ✅
- **Phase 2 (Q1 2026)** - AI integration and VS Code extension
- **Phase 3 (Q2 2026)** - Web framework and database support
- **Phase 4 (Q3 2026)** - Production deployment tools
- **Phase 5 (Q4 2026)** - Multi-language support

See [ROADMAP.md](docs/ROADMAP.md) for details.

## 🤝 Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## 📄 License

MIT License - see [LICENSE](LICENSE) for details.

## 🙏 Acknowledgments

MayLang is built with the vision of making programming accessible to everyone and eliminating tech debt through natural language.

---

**Made with ❤️ by the MayLang community**

[Website](https://maylang.dev) • [Documentation](docs/) • [Examples](examples/) • [Community](https://discord.gg/maylang)
