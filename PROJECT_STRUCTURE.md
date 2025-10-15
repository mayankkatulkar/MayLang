# MayLang Project Structure

## Directory Overview

```
maylang/
├── src/maylang/          # Main source code
├── tests/                # Test suite
├── docs/                 # Documentation
├── examples/             # Example programs
├── vscode-extension/     # VS Code extension
├── scripts/              # Development scripts
└── tools/                # Development tools
```

## Source Code Structure

```
src/maylang/
├── __init__.py
├── __main__.py          # Entry point for `python -m maylang`
│
├── parser/              # Parsing and AST
│   ├── __init__.py
│   ├── lexer.py        # Tokenization
│   ├── parser.py       # Grammar parsing
│   ├── ast_builder.py  # AST construction
│   ├── grammar.py      # Grammar definition
│   └── types.py        # AST node types
│
├── ai/                  # AI integration
│   ├── __init__.py
│   ├── engine.py       # Main AI engine
│   ├── providers/      # AI provider implementations
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── openai.py
│   │   ├── anthropic.py
│   │   └── local.py
│   ├── prompts/        # Prompt templates
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── transpile.py
│   │   └── optimize.py
│   ├── cache.py        # Response caching
│   └── validator.py    # Code validation
│
├── codegen/            # Code generation
│   ├── __init__.py
│   ├── python_emitter.py
│   ├── optimizer.py
│   ├── formatter.py
│   └── type_checker.py
│
├── cli/                # Command-line interface
│   ├── __init__.py
│   ├── main.py
│   ├── commands/
│   │   ├── __init__.py
│   │   ├── run.py
│   │   ├── build.py
│   │   ├── init.py
│   │   ├── test.py
│   │   └── deploy.py
│   └── utils.py
│
├── runtime/            # Runtime utilities
│   ├── __init__.py
│   ├── executor.py
│   ├── debugger.py
│   └── profiler.py
│
├── stdlib/             # Standard library
│   ├── __init__.py
│   ├── io.my
│   ├── http.my
│   ├── json.my
│   ├── datetime.my
│   └── collections.my
│
├── package/            # Package management
│   ├── __init__.py
│   ├── manager.py
│   ├── registry.py
│   └── resolver.py
│
├── utils/              # Utilities
│   ├── __init__.py
│   ├── config.py
│   ├── logger.py
│   ├── errors.py
│   └── helpers.py
│
└── version.py          # Version information
```

## Test Structure

```
tests/
├── unit/               # Unit tests
│   ├── test_lexer.py
│   ├── test_parser.py
│   ├── test_ast.py
│   ├── test_ai.py
│   └── test_codegen.py
│
├── integration/        # Integration tests
│   ├── test_end_to_end.py
│   ├── test_examples.py
│   └── test_stdlib.py
│
├── fixtures/           # Test fixtures
│   ├── sample_programs/
│   └── expected_outputs/
│
└── conftest.py         # Pytest configuration
```

## Examples

```
examples/
├── hello_world/
│   └── hello.my
├── algorithms/
│   ├── sorting.my
│   ├── searching.my
│   └── graphs.my
├── web_api/
│   ├── simple_api.my
│   ├── crud_api.my
│   └── auth_api.my
├── database/
│   ├── models.my
│   └── queries.my
└── leetcode/
    ├── two_sum.my
    ├── valid_parentheses.my
    └── longest_substring.my
```

## VS Code Extension

```
vscode-extension/
├── package.json
├── tsconfig.json
├── src/
│   ├── extension.ts
│   ├── languageServer.ts
│   ├── preview.ts
│   ├── debugger.ts
│   └── commands.ts
├── syntaxes/
│   └── maylang.tmLanguage.json
├── snippets/
│   └── maylang.json
└── themes/
    └── maylang-dark.json
```

## Scripts

```
scripts/
├── install.sh          # Installation script
├── test.sh             # Run tests
├── lint.sh             # Run linters
├── build.sh            # Build package
└── release.sh          # Release process
```

---

**Next Steps:**
1. Create directory structure: `mkdir -p src/maylang/{parser,ai,codegen,cli,runtime,stdlib,package,utils}`
2. Create test directories: `mkdir -p tests/{unit,integration,fixtures}`
3. Create examples: `mkdir -p examples/{algorithms,web_api,database,leetcode}`
4. Initialize Python package: `touch src/maylang/__init__.py`
