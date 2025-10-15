# MayLang System Architecture

**Version:** 1.0  
**Last Updated:** October 14, 2025

---

## Table of Contents

1. [Overview](#1-overview)
2. [System Components](#2-system-components)
3. [Data Flow](#3-data-flow)
4. [Component Details](#4-component-details)
5. [Technology Stack](#5-technology-stack)
6. [Deployment Architecture](#6-deployment-architecture)
7. [Security Architecture](#7-security-architecture)
8. [Scalability Considerations](#8-scalability-considerations)

---

## 1. Overview

### 1.1 Architecture Goals

MayLang's architecture is designed around these principles:

- **Modularity**: Independent, replaceable components
- **Extensibility**: Easy to add new features and targets
- **Performance**: Fast transpilation and execution
- **Reliability**: Deterministic, testable, error-resistant
- **Developer Experience**: Seamless integration with tools

### 1.2 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         Developer Interface                      │
├─────────────────┬──────────────────┬────────────────────────────┤
│   VS Code Ext   │    CLI Tool      │   Web Playground           │
└────────┬────────┴────────┬─────────┴──────────┬─────────────────┘
         │                 │                    │
         └─────────────────┼────────────────────┘
                           │
                    ┌──────▼──────┐
                    │   MayLang   │
                    │    Core     │
                    └──────┬──────┘
                           │
         ┌─────────────────┼─────────────────┐
         │                 │                 │
    ┌────▼────┐     ┌─────▼─────┐    ┌─────▼─────┐
    │ Parser  │     │ AI Engine │    │ Generator │
    └────┬────┘     └─────┬─────┘    └─────┬─────┘
         │                │                 │
         └────────────────┼─────────────────┘
                          │
                   ┌──────▼──────┐
                   │   Runtime   │
                   │   Python    │
                   └─────────────┘
```

---

## 2. System Components

### 2.1 Component Diagram

```
┌──────────────────────────────────────────────────────────────────┐
│                        MayLang Ecosystem                          │
├──────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │ Frontend Layer                                           │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │    │
│  │  │ VS Code Ext  │  │  CLI Tool    │  │   Web UI     │  │    │
│  │  └──────────────┘  └──────────────┘  └──────────────┘  │    │
│  └─────────────────────────────────────────────────────────┘    │
│                                                                   │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │ Core Layer                                               │    │
│  │  ┌────────────────────────────────────────────────┐     │    │
│  │  │ Compiler Pipeline                               │     │    │
│  │  │  ┌────────┐  ┌─────────┐  ┌──────────────┐    │     │    │
│  │  │  │ Lexer  │→ │ Parser  │→ │ AST Builder  │    │     │    │
│  │  │  └────────┘  └─────────┘  └──────────────┘    │     │    │
│  │  └────────────────────────────────────────────────┘     │    │
│  │                                                           │    │
│  │  ┌────────────────────────────────────────────────┐     │    │
│  │  │ AI Transpilation Engine                        │     │    │
│  │  │  ┌──────────┐  ┌──────────┐  ┌────────────┐  │     │    │
│  │  │  │ Semantic │→ │ AI Model │→ │ Validator  │  │     │    │
│  │  │  │ Analyzer │  │ Provider │  │            │  │     │    │
│  │  │  └──────────┘  └──────────┘  └────────────┘  │     │    │
│  │  └────────────────────────────────────────────────┘     │    │
│  │                                                           │    │
│  │  ┌────────────────────────────────────────────────┐     │    │
│  │  │ Code Generation                                 │     │    │
│  │  │  ┌──────────┐  ┌──────────┐  ┌────────────┐  │     │    │
│  │  │  │ Python   │  │ Type     │  │ Optimizer  │  │     │    │
│  │  │  │ Emitter  │  │ Checker  │  │            │  │     │    │
│  │  │  └──────────┘  └──────────┘  └────────────┘  │     │    │
│  │  └────────────────────────────────────────────────┘     │    │
│  └─────────────────────────────────────────────────────────┘    │
│                                                                   │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │ Runtime Layer                                            │    │
│  │  ┌────────────┐  ┌────────────┐  ┌──────────────┐     │    │
│  │  │ Executor   │  │ Debugger   │  │ Profiler     │     │    │
│  │  └────────────┘  └────────────┘  └──────────────┘     │    │
│  └─────────────────────────────────────────────────────────┘    │
│                                                                   │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │ Services Layer                                           │    │
│  │  ┌────────────┐  ┌────────────┐  ┌──────────────┐     │    │
│  │  │ Package    │  │ Cache      │  │ Config       │     │    │
│  │  │ Manager    │  │ System     │  │ Manager      │     │    │
│  │  └────────────┘  └────────────┘  └──────────────┘     │    │
│  └─────────────────────────────────────────────────────────┘    │
│                                                                   │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │ Data Layer                                               │    │
│  │  ┌────────────┐  ┌────────────┐  ┌──────────────┐     │    │
│  │  │ AST Cache  │  │ Code Cache │  │ Registry DB  │     │    │
│  │  └────────────┘  └────────────┘  └──────────────┘     │    │
│  └─────────────────────────────────────────────────────────┘    │
└──────────────────────────────────────────────────────────────────┘
```

### 2.2 Component Responsibilities

| Component | Responsibility | Input | Output |
|-----------|---------------|-------|--------|
| **Lexer** | Tokenize .my source | Raw text | Token stream |
| **Parser** | Build parse tree | Tokens | Parse tree |
| **AST Builder** | Create semantic tree | Parse tree | AST |
| **Semantic Analyzer** | Validate semantics | AST | Validated AST + context |
| **AI Provider** | Generate code | AST + context | Python AST |
| **Validator** | Check generated code | Python AST | Valid/Invalid + issues |
| **Python Emitter** | Emit Python code | Python AST | Python source |
| **Type Checker** | Verify types | Python code | Type errors |
| **Optimizer** | Improve performance | Python code | Optimized code |
| **Executor** | Run code | Python code | Output/errors |
| **Package Manager** | Handle dependencies | Package requests | Installed packages |
| **Cache System** | Store results | Key-value pairs | Cached data |

---

## 3. Data Flow

### 3.1 Transpilation Pipeline

```
┌─────────────┐
│ hello.my    │
│ (Source)    │
└──────┬──────┘
       │
       ▼
┌─────────────────────────────────────────┐
│ 1. LEXICAL ANALYSIS                     │
│ ┌─────────────────────────────────┐    │
│ │ Lexer: Tokenize source text     │    │
│ │ Input:  "When calculating..."   │    │
│ │ Output: [WHEN, CALCULATING, ...]│    │
│ └─────────────────────────────────┘    │
└──────┬──────────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────────┐
│ 2. SYNTAX ANALYSIS                      │
│ ┌─────────────────────────────────┐    │
│ │ Parser: Build parse tree        │    │
│ │ Grammar: Natural narrative rules│    │
│ │ Output: Hierarchical tree       │    │
│ └─────────────────────────────────┘    │
└──────┬──────────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────────┐
│ 3. SEMANTIC ANALYSIS                    │
│ ┌─────────────────────────────────┐    │
│ │ AST Builder: Add semantics      │    │
│ │ - Resolve references            │    │
│ │ - Type inference                │    │
│ │ - Scope management              │    │
│ └─────────────────────────────────┘    │
└──────┬──────────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────────┐
│ 4. CONTEXT ENRICHMENT                   │
│ ┌─────────────────────────────────┐    │
│ │ - Import resolution             │    │
│ │ - Standard library injection    │    │
│ │ - Type hints from context       │    │
│ └─────────────────────────────────┘    │
└──────┬──────────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────────┐
│ 5. AI TRANSPILATION                     │
│ ┌─────────────────────────────────┐    │
│ │ Cache Check                      │    │
│ │   ├─ Hit: Return cached code    │    │
│ │   └─ Miss: Call AI model        │    │
│ │                                  │    │
│ │ AI Model Provider                │    │
│ │   ├─ OpenAI GPT-4               │    │
│ │   ├─ Anthropic Claude           │    │
│ │   └─ Local LLM                  │    │
│ │                                  │    │
│ │ Prompt Engineering               │    │
│ │   ├─ AST context                │    │
│ │   ├─ Type requirements          │    │
│ │   ├─ Standard library           │    │
│ │   └─ Best practices             │    │
│ └─────────────────────────────────┘    │
└──────┬──────────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────────┐
│ 6. CODE VALIDATION                      │
│ ┌─────────────────────────────────┐    │
│ │ - Syntax validation             │    │
│ │ - Type checking (MyPy)          │    │
│ │ - Lint checking (Pylint)        │    │
│ │ - Security scanning             │    │
│ └─────────────────────────────────┘    │
└──────┬──────────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────────┐
│ 7. OPTIMIZATION                         │
│ ┌─────────────────────────────────┐    │
│ │ - Dead code elimination         │    │
│ │ - Constant folding              │    │
│ │ - Algorithm optimization        │    │
│ └─────────────────────────────────┘    │
└──────┬──────────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────────┐
│ 8. CODE GENERATION                      │
│ ┌─────────────────────────────────┐    │
│ │ Python Emitter                  │    │
│ │ - Format code (Black)           │    │
│ │ - Add imports                   │    │
│ │ - Generate docstrings           │    │
│ │ - Add type hints                │    │
│ └─────────────────────────────────┘    │
└──────┬──────────────────────────────────┘
       │
       ▼
┌─────────────┐
│ hello.py    │
│ (Output)    │
└─────────────┘
```

### 3.2 Execution Flow

```
User Command: maylang run app.my

┌──────────────┐
│ CLI Entry    │
└──────┬───────┘
       │
       ▼
┌──────────────────┐     ┌────────────┐
│ Check Cache      │────▶│ Cache Hit? │
└──────────────────┘     └─────┬──────┘
                               │
                ┌──────────────┴──────────────┐
                │ Yes                    No   │
                ▼                             ▼
         ┌─────────────┐          ┌──────────────────┐
         │ Load .py    │          │ Transpile .my    │
         │ from cache  │          │ (Pipeline above) │
         └──────┬──────┘          └────────┬─────────┘
                │                          │
                │                          ▼
                │                  ┌───────────────┐
                │                  │ Cache Result  │
                │                  └───────┬───────┘
                │                          │
                └──────────────────────────┘
                                  │
                                  ▼
                         ┌────────────────┐
                         │ Execute Python │
                         └────────┬───────┘
                                  │
                                  ▼
                         ┌────────────────┐
                         │ Display Output │
                         └────────────────┘
```

---

## 4. Component Details

### 4.1 Parser Module

**Location**: `src/maylang/parser/`

**Architecture**:
```
parser/
├── __init__.py
├── lexer.py          # Tokenization
├── parser.py         # Grammar rules
├── ast_builder.py    # AST construction
├── grammar.py        # Narrative grammar definition
└── types.py          # AST node types
```

**Key Classes**:

```python
class Lexer:
    """Tokenizes MayLang source code"""
    def tokenize(source: str) -> List[Token]
    
class Parser:
    """Parses token stream into parse tree"""
    def parse(tokens: List[Token]) -> ParseTree
    
class ASTBuilder:
    """Converts parse tree to AST"""
    def build(parse_tree: ParseTree) -> AST
    
class AST:
    """Abstract Syntax Tree representation"""
    nodes: List[ASTNode]
    symbols: SymbolTable
    types: TypeInfo
```

**Grammar Patterns**:

```
# Function definition
WHEN <action> FOR <entity>:
    <body>

# Conditional
IF <condition>:
    <then_body>
OTHERWISE:
    <else_body>

# Loop
FOR EACH <item> IN <collection>:
    <body>

# Variable assignment
SET <variable> TO <value>
LET <variable> BE <value>

# Return
RETURN <value>
GIVE BACK <value>
```

### 4.2 AI Engine Module

**Location**: `src/maylang/ai/`

**Architecture**:
```
ai/
├── __init__.py
├── engine.py         # Main AI engine
├── providers/
│   ├── openai.py     # OpenAI integration
│   ├── anthropic.py  # Claude integration
│   └── local.py      # Local model support
├── prompts/
│   ├── base.py       # Base prompt templates
│   ├── transpile.py  # Transpilation prompts
│   └── optimize.py   # Optimization prompts
├── cache.py          # Response caching
└── validator.py      # Code validation
```

**Key Classes**:

```python
class AIEngine:
    """Main AI transpilation engine"""
    def transpile(ast: AST, context: Context) -> PythonCode
    
class AIProvider(ABC):
    """Abstract AI provider"""
    @abstractmethod
    def generate(prompt: str, context: dict) -> str
    
class OpenAIProvider(AIProvider):
    """OpenAI GPT-4 implementation"""
    model: str = "gpt-4-turbo"
    
class CacheManager:
    """Manages transpilation cache"""
    def get(key: str) -> Optional[PythonCode]
    def set(key: str, value: PythonCode) -> None
    
class CodeValidator:
    """Validates generated code"""
    def validate(code: str) -> ValidationResult
```

**Prompt Engineering**:

```python
TRANSPILE_PROMPT = """
You are a Python code generator for MayLang.

Context:
- AST: {ast}
- Variables in scope: {variables}
- Expected return type: {return_type}
- Standard library available: {stdlib}

Requirements:
1. Generate idiomatic Python 3.11+ code
2. Add type hints for all functions
3. Include docstrings
4. Handle edge cases
5. Use efficient algorithms
6. Follow PEP 8

Narrative:
{narrative}

Generate only the Python code, no explanations.
"""
```

### 4.3 Code Generator Module

**Location**: `src/maylang/codegen/`

**Architecture**:
```
codegen/
├── __init__.py
├── python_emitter.py  # Python code emission
├── optimizer.py       # Code optimization
├── formatter.py       # Code formatting
└── type_checker.py    # Type verification
```

**Key Classes**:

```python
class PythonEmitter:
    """Emits formatted Python code"""
    def emit(python_ast: PythonAST) -> str
    
class Optimizer:
    """Optimizes generated code"""
    def optimize(code: str) -> str
    
class TypeChecker:
    """Verifies type correctness"""
    def check(code: str) -> List[TypeError]
```

### 4.4 CLI Module

**Location**: `src/maylang/cli/`

**Architecture**:
```
cli/
├── __init__.py
├── main.py           # Entry point
├── commands/
│   ├── run.py        # Run command
│   ├── build.py      # Build command
│   ├── init.py       # Init command
│   ├── test.py       # Test command
│   └── deploy.py     # Deploy command
└── utils.py          # Utilities
```

**Command Structure**:

```bash
maylang <command> [options] [arguments]

Commands:
  run <file.my>              Run a MayLang file
  build <file.my>            Transpile to Python
  init <name>                Create new project
  test                       Run tests
  deploy --target <platform> Deploy application
  install <package>          Install package
  publish                    Publish package
```

### 4.5 VS Code Extension

**Location**: `vscode-extension/`

**Architecture**:
```
vscode-extension/
├── package.json
├── src/
│   ├── extension.ts       # Main extension
│   ├── languageServer.ts  # Language server
│   ├── preview.ts         # Live preview
│   ├── debugger.ts        # Debug adapter
│   └── commands.ts        # VS Code commands
├── syntaxes/
│   └── maylang.tmLanguage.json
└── snippets/
    └── maylang.json
```

**Features Implemented**:

1. **Syntax Highlighting** - TextMate grammar
2. **IntelliSense** - Language server protocol
3. **Live Preview** - Side-by-side .my and .py
4. **Debugging** - Debug adapter protocol
5. **Commands** - VS Code command palette integration

---

## 5. Technology Stack

### 5.1 Core Technologies

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Language** | Python 3.11+ | Implementation language |
| **Parser** | Custom LL(k) Parser | Narrative parsing |
| **AI** | OpenAI GPT-4, Claude | Code generation |
| **Type System** | MyPy | Type checking |
| **Formatter** | Black | Code formatting |
| **Linter** | Pylint, Ruff | Code quality |
| **Testing** | Pytest | Unit/integration tests |
| **CLI** | Click | Command-line interface |
| **Extension** | TypeScript, VS Code API | IDE integration |

### 5.2 Dependencies

**Core Dependencies**:
```toml
[tool.poetry.dependencies]
python = "^3.11"
click = "^8.1.0"           # CLI framework
openai = "^1.0.0"          # OpenAI API
anthropic = "^0.8.0"       # Claude API
pydantic = "^2.0.0"        # Data validation
rich = "^13.0.0"           # Terminal formatting
```

**Development Dependencies**:
```toml
[tool.poetry.dev-dependencies]
pytest = "^7.4.0"          # Testing
mypy = "^1.7.0"            # Type checking
black = "^23.0.0"          # Formatting
ruff = "^0.1.0"            # Linting
pre-commit = "^3.5.0"      # Git hooks
```

### 5.3 External Services

| Service | Purpose | Fallback |
|---------|---------|----------|
| **OpenAI API** | Primary AI provider | Claude API |
| **Anthropic API** | Secondary AI provider | Local LLM |
| **Package Registry** | Package hosting | GitHub releases |
| **Analytics** | Usage tracking | Optional |

---

## 6. Deployment Architecture

### 6.1 Local Installation

```
User Machine
├── Python 3.11+ Runtime
├── MayLang CLI (pip install maylang)
├── VS Code Extension (marketplace)
└── Cache Directory (~/.maylang/cache/)
```

### 6.2 Cloud Service (Future)

```
┌────────────────────────────────────────┐
│ CDN (CloudFlare)                       │
│ - Static assets                        │
│ - Web playground                       │
└────────────┬───────────────────────────┘
             │
┌────────────▼───────────────────────────┐
│ Load Balancer (AWS ALB)                │
└────────────┬───────────────────────────┘
             │
    ┌────────┴────────┐
    │                 │
┌───▼────┐      ┌────▼────┐
│ API    │      │ API     │
│ Server │      │ Server  │
│ (Node) │      │ (Node)  │
└───┬────┘      └────┬────┘
    │                │
    └────────┬───────┘
             │
┌────────────▼───────────────────────────┐
│ Transpilation Workers (Python)         │
│ - Auto-scaling                         │
│ - Queue-based (SQS)                    │
└────────────┬───────────────────────────┘
             │
    ┌────────┴────────┐
    │                 │
┌───▼────┐      ┌────▼────────┐
│ Redis  │      │ PostgreSQL  │
│ Cache  │      │ Registry DB │
└────────┘      └─────────────┘
```

### 6.3 Package Registry

```
MayLang Package Registry
├── Package Storage (S3)
├── Metadata Database (PostgreSQL)
├── Search Index (Elasticsearch)
└── CDN Distribution (CloudFront)
```

---

## 7. Security Architecture

### 7.1 Security Layers

```
┌─────────────────────────────────────┐
│ Input Validation Layer               │
│ - Sanitize user input               │
│ - Prevent code injection            │
└─────────────┬───────────────────────┘
              │
┌─────────────▼───────────────────────┐
│ AI Safety Layer                     │
│ - Filter unsafe patterns            │
│ - Rate limiting                     │
│ - Content policy enforcement        │
└─────────────┬───────────────────────┘
              │
┌─────────────▼───────────────────────┐
│ Code Validation Layer               │
│ - Static analysis                   │
│ - Security scanning                 │
│ - Dependency checking               │
└─────────────┬───────────────────────┘
              │
┌─────────────▼───────────────────────┐
│ Execution Sandbox                   │
│ - Resource limits                   │
│ - Network isolation (optional)      │
│ - File system restrictions          │
└─────────────────────────────────────┘
```

### 7.2 Security Measures

| Threat | Mitigation |
|--------|------------|
| **Code Injection** | Input sanitization, AST validation |
| **Unsafe AI Output** | Pattern filtering, code scanning |
| **Dependency Vulnerabilities** | Automated CVE scanning |
| **Resource Exhaustion** | Execution timeouts, memory limits |
| **API Key Exposure** | Environment variables, secrets management |
| **Malicious Packages** | Package signing, community review |

---

## 8. Scalability Considerations

### 8.1 Horizontal Scaling

- **Stateless design**: No shared state between requests
- **Cache-first**: Minimize AI calls through aggressive caching
- **Queue-based**: Background transpilation for large projects
- **Auto-scaling**: Scale workers based on queue depth

### 8.2 Performance Optimizations

| Optimization | Impact | Implementation |
|--------------|--------|----------------|
| **Response Caching** | 100x faster | Hash-based cache |
| **Parallel Processing** | 4x faster | Multi-file parallel transpilation |
| **Incremental Compilation** | 10x faster | Only transpile changed files |
| **Code Precompilation** | Instant | Pre-transpile standard library |
| **Lazy Loading** | Faster startup | Import modules on demand |

### 8.3 Resource Management

```python
# Memory budgets
MAX_AST_SIZE = 100_000 nodes
MAX_FILE_SIZE = 10 MB
MAX_PROJECT_FILES = 10_000

# Execution limits
TRANSPILE_TIMEOUT = 30 seconds
EXECUTION_TIMEOUT = 300 seconds
MAX_AI_RETRIES = 3
```

---

## 9. Monitoring and Observability

### 9.1 Metrics

- **Transpilation Success Rate**: % of successful transpilations
- **Average Transpilation Time**: P50, P95, P99 latencies
- **Cache Hit Rate**: % of cache hits vs misses
- **Error Rate**: Errors per 1000 requests
- **AI Token Usage**: Tokens consumed per day

### 9.2 Logging

```python
# Structured logging
LOG_FORMAT = {
    "timestamp": "ISO8601",
    "level": "INFO|WARN|ERROR",
    "component": "parser|ai|codegen",
    "message": "...",
    "context": {...},
    "trace_id": "uuid"
}
```

---

## 10. Future Architecture Enhancements

### 10.1 Roadmap

**Q1 2026**: Multi-language targets (Node.js, Go)  
**Q2 2026**: Distributed transpilation cluster  
**Q3 2026**: Custom AI model training  
**Q4 2026**: Real-time collaboration features  

### 10.2 Extensibility Points

- **Plugin System**: Custom transpilation rules
- **Language Targets**: Add new output languages
- **AI Providers**: Integrate new models
- **IDE Support**: JetBrains, Sublime, Vim

---

**End of Architecture Document**

*For implementation details, see individual component READMEs in the codebase.*
