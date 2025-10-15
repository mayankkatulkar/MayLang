"""
MayLang CLI - Command Line Interface

Run MayLang programs from the terminal.
"""

import sys
import argparse
import os
from pathlib import Path

try:
    from maylang.version import __version__
except ImportError:
    __version__ = "0.1.0"

try:
    from maylang.parser.parser import Parser
    from maylang.ai.engine import AIEngine
    from maylang.codegen.python_emitter import PythonGenerator
    IMPORTS_AVAILABLE = True
except ImportError:
    IMPORTS_AVAILABLE = False


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="MayLang - Natural Narrative Programming Language",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run a MayLang file
  maylang run examples/hello_world.my
  
  # Compile to Python
  maylang compile examples/fibonacci.my -o fibonacci.py
  
  # Use AI transpiler
  maylang run --ai examples/two_sum.my
  
  # Show generated code
  maylang show examples/api.my
        """
    )
    
    parser.add_argument('--version', action='version', version=f'MayLang {__version__}')
    
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')
    
    # Run command
    run_parser = subparsers.add_parser('run', help='Run a MayLang file')
    run_parser.add_argument('file', help='MayLang file to run')
    run_parser.add_argument('--ai', action='store_true', help='Use AI transpiler')
    run_parser.add_argument('--provider', default='openai', 
                          choices=['openai', 'anthropic', 'local'],
                          help='AI provider to use')
    run_parser.add_argument('--model', help='Specific AI model to use')
    run_parser.add_argument('--args', nargs='*', help='Arguments to pass to the program')
    
    # Compile command
    compile_parser = subparsers.add_parser('compile', help='Compile MayLang to Python')
    compile_parser.add_argument('file', help='MayLang file to compile')
    compile_parser.add_argument('-o', '--output', help='Output file (default: stdout)')
    compile_parser.add_argument('--ai', action='store_true', help='Use AI transpiler')
    compile_parser.add_argument('--provider', default='openai',
                               choices=['openai', 'anthropic', 'local'],
                               help='AI provider to use')
    
    # Show command
    show_parser = subparsers.add_parser('show', help='Show generated Python code')
    show_parser.add_argument('file', help='MayLang file to show')
    show_parser.add_argument('--ai', action='store_true', help='Use AI transpiler')
    
    # Init command
    init_parser = subparsers.add_parser('init', help='Initialize a new MayLang project')
    init_parser.add_argument('name', help='Project name')
    init_parser.add_argument('--template', choices=['web-api', 'cli', 'leetcode', 'fullstack'],
                           default='cli', help='Project template')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return 0
    
    if args.command == 'run':
        return run_file(args)
    elif args.command == 'compile':
        return compile_file(args)
    elif args.command == 'show':
        return show_file(args)
    elif args.command == 'init':
        return init_project(args)
    
    return 0


def run_file(args):
    """Run a MayLang file."""
    if not IMPORTS_AVAILABLE:
        print("Error: MayLang modules not properly installed", file=sys.stderr)
        return 1
    
    if not os.path.exists(args.file):
        print(f"Error: File '{args.file}' not found", file=sys.stderr)
        return 1
    
    try:
        # Compile the file
        python_code = compile_maylang_file(args.file, args.ai, args.provider, 
                                          getattr(args, 'model', None))
        
        # Execute the generated Python code
        print(f"Running {args.file}...")
        print("-" * 50)
        
        exec_globals = {'__name__': '__main__'}
        exec(python_code, exec_globals)
        
        return 0
    
    except Exception as e:
        print(f"Error running file: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        return 1


def compile_file(args):
    """Compile a MayLang file to Python."""
    if not IMPORTS_AVAILABLE:
        print("Error: MayLang modules not properly installed", file=sys.stderr)
        return 1
    
    if not os.path.exists(args.file):
        print(f"Error: File '{args.file}' not found", file=sys.stderr)
        return 1
    
    try:
        python_code = compile_maylang_file(args.file, args.ai, args.provider, 
                                          getattr(args, 'model', None))
        
        if args.output:
            # Write to file
            with open(args.output, 'w') as f:
                f.write(python_code)
            print(f"Compiled {args.file} -> {args.output}")
        else:
            # Print to stdout
            print(python_code)
        
        return 0
    
    except Exception as e:
        print(f"Error compiling file: {e}", file=sys.stderr)
        return 1


def show_file(args):
    """Show the generated Python code for a MayLang file."""
    if not IMPORTS_AVAILABLE:
        print("Error: MayLang modules not properly installed", file=sys.stderr)
        return 1
    
    if not os.path.exists(args.file):
        print(f"Error: File '{args.file}' not found", file=sys.stderr)
        return 1
    
    try:
        python_code = compile_maylang_file(args.file, args.ai, 
                                          getattr(args, 'provider', 'openai'),
                                          getattr(args, 'model', None))
        
        print(f"Generated Python code for {args.file}:")
        print("=" * 70)
        print(python_code)
        print("=" * 70)
        
        return 0
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


def compile_maylang_file(filepath: str, use_ai: bool = False, 
                        provider: str = 'openai', model: str = None) -> str:
    """Compile a MayLang file to Python code."""
    if not IMPORTS_AVAILABLE:
        raise ImportError("MayLang modules not available")
    
    # Parse the file
    parser = Parser()
    ast = parser.parse_file(filepath)
    
    if use_ai:
        # Use AI transpiler
        ai_engine = AIEngine(provider=provider, model=model)
        return ai_engine.transpile(ast)
    else:
        # Use template-based generator
        generator = PythonGenerator()
        return generator.generate(ast)


def init_project(args):
    """Initialize a new MayLang project."""
    project_name = args.name
    template = args.template
    
    print(f"Creating MayLang project: {project_name}")
    print(f"Template: {template}")
    
    # Create project directory
    project_dir = Path(project_name)
    project_dir.mkdir(exist_ok=True)
    
    # Create subdirectories
    (project_dir / "src").mkdir(exist_ok=True)
    (project_dir / "tests").mkdir(exist_ok=True)
    
    # Create main file based on template
    main_file = project_dir / "src" / "main.my"
    
    templates = {
        'cli': """# MayLang CLI Application

Create a function called main that:
    Print "Welcome to MayLang!"
    
When the program runs:
    Call main
""",
        'web-api': """# MayLang Web API

Create an API endpoint at GET /users that:
    Fetch all users from the database
    Return them as JSON
    
Create an API endpoint at POST /users that:
    Take user data from the request
    Validate the email and name
    Save the new user to the database
    Return success message

Start the API server on port 8000
""",
        'leetcode': """# LeetCode Problem Solution

Create a function called two_sum that:
    Takes a list of numbers and a target number
    
    For each number in the list:
        For each other number:
            If the two numbers add up to the target:
                Return their indices
    
    If no solution found:
        Return empty list
""",
        'fullstack': """# Full Stack Application

# Database Model
Create a User model with:
    - id (auto-generated)
    - email (unique, required)
    - name (required)
    - created_at (timestamp)

# API Endpoint
Create an endpoint at GET /api/users that:
    Returns all users

# Frontend Page
Create a page that:
    Shows a list of all users
    Has a form to add new users
"""
    }
    
    with open(main_file, 'w') as f:
        f.write(templates.get(template, templates['cli']))
    
    # Create README
    readme_file = project_dir / "README.md"
    with open(readme_file, 'w') as f:
        f.write(f"""# {project_name}

A MayLang project created with the {template} template.

## Running

```bash
maylang run src/main.my
```

## Compiling to Python

```bash
maylang compile src/main.my -o dist/main.py
```

## Using AI Transpiler

```bash
maylang run --ai src/main.my
```
""")
    
    print(f"✓ Project created successfully!")
    print(f"\nNext steps:")
    print(f"  cd {project_name}")
    print(f"  maylang run src/main.my")
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
