#!/usr/bin/env python3
"""
Test script for MayLang implementation
Run this to verify the parser and code generation work
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from maylang.parser.parser import Parser
from maylang.codegen.python_emitter import PythonGenerator
from maylang.ai.engine import AIEngine


def test_hello_world():
    """Test parsing and generating hello world."""
    print("=" * 70)
    print("TEST 1: Hello World")
    print("=" * 70)
    
    hello_world = """
Create a function called greet that:
    Print "Hello, World!"

When the program runs:
    Call greet
"""
    
    parser = Parser()
    ast = parser.parse(hello_world)
    
    print(f"\nParsed {len(ast.root.statements)} top-level statements")
    print(f"AST: {ast}")
    
    generator = PythonGenerator()
    python_code = generator.generate(ast)
    
    print("\nGenerated Python code:")
    print("-" * 70)
    print(python_code)
    print("-" * 70)
    
    return True


def test_fibonacci():
    """Test fibonacci example."""
    print("\n" + "=" * 70)
    print("TEST 2: Fibonacci")
    print("=" * 70)
    
    fibonacci_code = """
Create a function called fibonacci that:
    Takes a number called n
    
    If n is less than 2:
        Return n
    
    Otherwise:
        Return fibonacci(n - 1) + fibonacci(n - 2)
"""
    
    parser = Parser()
    ast = parser.parse(fibonacci_code)
    
    print(f"\nParsed {len(ast.root.statements)} statements")
    
    generator = PythonGenerator()
    python_code = generator.generate(ast)
    
    print("\nGenerated Python code:")
    print("-" * 70)
    print(python_code)
    print("-" * 70)
    
    return True


def test_variables():
    """Test variable declarations."""
    print("\n" + "=" * 70)
    print("TEST 3: Variables")
    print("=" * 70)
    
    var_code = """
Set x to 10
Set y to 20
Set result to x plus y
"""
    
    parser = Parser()
    ast = parser.parse(var_code)
    
    print(f"\nParsed {len(ast.root.statements)} statements")
    
    for stmt in ast.root.statements:
        print(f"  - {stmt.node_type.value}: {stmt.name if hasattr(stmt, 'name') else 'N/A'}")
    
    generator = PythonGenerator()
    python_code = generator.generate(ast)
    
    print("\nGenerated Python code:")
    print("-" * 70)
    print(python_code)
    print("-" * 70)
    
    return True


def test_loops():
    """Test loop parsing."""
    print("\n" + "=" * 70)
    print("TEST 4: Loops")
    print("=" * 70)
    
    loop_code = """
For each item in items:
    Print item
"""
    
    parser = Parser()
    ast = parser.parse(loop_code)
    
    print(f"\nParsed {len(ast.root.statements)} statements")
    
    generator = PythonGenerator()
    python_code = generator.generate(ast)
    
    print("\nGenerated Python code:")
    print("-" * 70)
    print(python_code)
    print("-" * 70)
    
    return True


def test_ai_engine():
    """Test AI engine (without actually calling API)."""
    print("\n" + "=" * 70)
    print("TEST 5: AI Engine")
    print("=" * 70)
    
    code = """
Create a function called add that:
    Takes two numbers
    Returns their sum
"""
    
    parser = Parser()
    ast = parser.parse(code)
    
    ai_engine = AIEngine(provider="openai")
    print(f"AI Engine initialized with provider: {ai_engine.provider}")
    print(f"Model: {ai_engine.model}")
    
    # Convert to intent
    intent = ai_engine._ast_to_intent(ast)
    print("\nConverted to intent:")
    print("-" * 70)
    print(intent)
    print("-" * 70)
    
    return True


def test_file_parsing():
    """Test parsing actual .my files."""
    print("\n" + "=" * 70)
    print("TEST 6: File Parsing")
    print("=" * 70)
    
    example_file = "examples/hello_world.my"
    
    if os.path.exists(example_file):
        parser = Parser()
        ast = parser.parse_file(example_file)
        
        print(f"\nParsed {example_file}")
        print(f"Statements: {len(ast.root.statements)}")
        
        generator = PythonGenerator()
        python_code = generator.generate(ast)
        
        print("\nGenerated Python code:")
        print("-" * 70)
        print(python_code)
        print("-" * 70)
    else:
        print(f"File not found: {example_file}")
        return False
    
    return True


def main():
    """Run all tests."""
    print("\n")
    print("*" * 70)
    print("*" + " " * 20 + "MAYLANG TEST SUITE" + " " * 21 + "*")
    print("*" * 70)
    
    tests = [
        test_hello_world,
        test_fibonacci,
        test_variables,
        test_loops,
        test_ai_engine,
        test_file_parsing,
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append((test.__name__, result, None))
        except Exception as e:
            results.append((test.__name__, False, str(e)))
            import traceback
            traceback.print_exc()
    
    # Print summary
    print("\n")
    print("=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    
    passed = 0
    failed = 0
    
    for name, result, error in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status:10} {name}")
        if error:
            print(f"           Error: {error}")
        
        if result:
            passed += 1
        else:
            failed += 1
    
    print("-" * 70)
    print(f"Total: {len(results)} | Passed: {passed} | Failed: {failed}")
    print("=" * 70)
    
    return 0 if failed == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
