"""
MayLang Parser - Converts natural narrative code to AST

This parser understands natural language programming constructs and
converts them into an Abstract Syntax Tree for code generation.
"""

import re
from typing import List, Optional, Dict, Any
from maylang.parser.types import (
    AST, Program, ASTNode, FunctionDef, VariableDecl, 
    IfStatement, ForLoop, WhileLoop, BinaryOp, Literal,
    NodeType, SourceLocation
)


class Parser:
    """
    MayLang Parser - Converts natural narrative to AST
    
    Example:
        Create a function called calculate_total that:
            Takes a list of numbers
            Adds them all together
            Returns the sum
    """
    
    def __init__(self):
        self.current_line = 0
        self.lines = []
        self.indent_level = 0
        
        # Natural language patterns
        self.patterns = {
            'function': [
                r'create (?:a )?function (?:called |named )?(\w+)',
                r'define (?:a )?function (\w+)',
                r'make (?:a )?function (\w+)',
            ],
            'parameter': [
                r'(?:that )?takes? (?:a |an )?(.+)',
                r'(?:with )?parameter[s]? (.+)',
                r'accepting (.+)',
            ],
            'return': [
                r'returns? (.+)',
                r'gives? back (.+)',
                r'outputs? (.+)',
            ],
            'variable': [
                r'(?:create |make |set )?(?:a |an )?(?:variable )?(\w+) (?:to |as |equals?) (.+)',
                r'let (\w+) be (.+)',
                r'store (.+) in (\w+)',
            ],
            'if': [
                r'if (.+?) then',
                r'when (.+?),',
                r'in case (.+?),',
            ],
            'loop_for': [
                r'for each (\w+) in (.+)',
                r'loop through (.+) as (\w+)',
                r'iterate over (.+) using (\w+)',
            ],
            'loop_while': [
                r'while (.+)',
                r'keep (?:doing |running )?(?:this )?as long as (.+)',
                r'repeat (?:this )?while (.+)',
            ],
            'operation': [
                r'add (.+?) (?:and |to )(.+)',
                r'subtract (.+?) from (.+)',
                r'multiply (.+?) (?:by |and )(.+)',
                r'divide (.+?) by (.+)',
            ],
            'comparison': [
                r'(.+?) (?:is )?(?:greater than|>) (.+)',
                r'(.+?) (?:is )?(?:less than|<) (.+)',
                r'(.+?) (?:is )?(?:equal to|equals|==) (.+)',
                r'(.+?) (?:is )?(?:not equal to|!=) (.+)',
            ]
        }
    
    def parse_file(self, filepath: str) -> AST:
        """Parse a .my file into an AST."""
        with open(filepath, 'r') as f:
            content = f.read()
        return self.parse(content, filepath)
    
    def parse(self, source: str, filename: Optional[str] = None) -> AST:
        """Parse MayLang source code into an AST."""
        self.lines = source.split('\n')
        self.current_line = 0
        
        program = Program(node_type=NodeType.PROGRAM, statements=[])
        
        while self.current_line < len(self.lines):
            line = self.lines[self.current_line].strip()
            
            if not line or line.startswith('#') or line.startswith('//'):
                self.current_line += 1
                continue
            
            # Parse the line
            node = self.parse_line(line)
            if node:
                program.statements.append(node)
            
            self.current_line += 1
        
        return AST(root=program, source_file=filename)
    
    def parse_line(self, line: str) -> Optional[ASTNode]:
        """Parse a single line of natural language code."""
        line_lower = line.lower()
        location = SourceLocation(line=self.current_line, column=0)
        
        # Try to match function definition
        for pattern in self.patterns['function']:
            match = re.search(pattern, line_lower)
            if match:
                func_name = match.group(1)
                return self.parse_function(func_name, location)
        
        # Try to match variable assignment
        for pattern in self.patterns['variable']:
            match = re.search(pattern, line_lower)
            if match:
                groups = match.groups()
                if len(groups) == 2:
                    var_name, value = groups
                    return VariableDecl(
                        node_type=NodeType.VARIABLE_DECL,
                        name=var_name.strip(),
                        value=self.parse_expression(value.strip()),
                        location=location
                    )
        
        # Try to match if statement
        for pattern in self.patterns['if']:
            match = re.search(pattern, line_lower)
            if match:
                condition = match.group(1)
                return self.parse_if_statement(condition, location)
        
        # Try to match for loop
        for pattern in self.patterns['loop_for']:
            match = re.search(pattern, line_lower)
            if match:
                groups = match.groups()
                if len(groups) == 2:
                    var, iterable = groups
                    return self.parse_for_loop(var.strip(), iterable.strip(), location)
        
        # Try to match while loop
        for pattern in self.patterns['loop_while']:
            match = re.search(pattern, line_lower)
            if match:
                condition = match.group(1)
                return self.parse_while_loop(condition, location)
        
        # If no pattern matches, create a generic metadata node
        return None
    
    def parse_function(self, name: str, location: SourceLocation) -> FunctionDef:
        """Parse a function definition with its body."""
        func = FunctionDef(node_type=NodeType.FUNCTION_DEF, name=name, location=location)
        
        # Look ahead for function body
        self.current_line += 1
        indent = self.get_indent_level(self.current_line)
        
        while self.current_line < len(self.lines):
            line = self.lines[self.current_line]
            current_indent = self.get_indent_level(self.current_line)
            
            # End of function body
            if current_indent <= indent and line.strip():
                self.current_line -= 1
                break
            
            line_content = line.strip()
            if not line_content:
                self.current_line += 1
                continue
            
            # Check for parameters
            for pattern in self.patterns['parameter']:
                match = re.search(pattern, line_content.lower())
                if match:
                    params = match.group(1)
                    func.parameters = self.parse_parameters(params)
                    self.current_line += 1
                    continue
            
            # Check for return statement
            for pattern in self.patterns['return']:
                match = re.search(pattern, line_content.lower())
                if match:
                    return_value = match.group(1)
                    func.metadata['return_intent'] = return_value
                    self.current_line += 1
                    continue
            
            # Parse as body statement
            node = self.parse_line(line_content)
            if node:
                func.body.append(node)
            
            self.current_line += 1
        
        return func
    
    def parse_if_statement(self, condition: str, location: SourceLocation) -> IfStatement:
        """Parse an if statement."""
        if_stmt = IfStatement(
            node_type=NodeType.IF_STATEMENT,
            condition=self.parse_expression(condition),
            location=location
        )
        
        # Parse then body
        self.current_line += 1
        indent = self.get_indent_level(self.current_line)
        
        while self.current_line < len(self.lines):
            line = self.lines[self.current_line]
            current_indent = self.get_indent_level(self.current_line)
            
            if current_indent <= indent and line.strip():
                # Check for else
                if 'otherwise' in line.lower() or 'else' in line.lower():
                    self.current_line += 1
                    # Parse else body
                    while self.current_line < len(self.lines):
                        else_line = self.lines[self.current_line]
                        else_indent = self.get_indent_level(self.current_line)
                        
                        if else_indent <= indent and else_line.strip():
                            self.current_line -= 1
                            break
                        
                        node = self.parse_line(else_line.strip())
                        if node:
                            if_stmt.else_body.append(node)
                        self.current_line += 1
                    break
                else:
                    self.current_line -= 1
                    break
            
            line_content = line.strip()
            if line_content:
                node = self.parse_line(line_content)
                if node:
                    if_stmt.then_body.append(node)
            
            self.current_line += 1
        
        return if_stmt
    
    def parse_for_loop(self, variable: str, iterable: str, location: SourceLocation) -> ForLoop:
        """Parse a for loop."""
        loop = ForLoop(node_type=NodeType.FOR_LOOP, 
            variable=variable,
            iterable=self.parse_expression(iterable),
            location=location
        )
        
        # Parse loop body
        self.current_line += 1
        indent = self.get_indent_level(self.current_line)
        
        while self.current_line < len(self.lines):
            line = self.lines[self.current_line]
            current_indent = self.get_indent_level(self.current_line)
            
            if current_indent <= indent and line.strip():
                self.current_line -= 1
                break
            
            line_content = line.strip()
            if line_content:
                node = self.parse_line(line_content)
                if node:
                    loop.body.append(node)
            
            self.current_line += 1
        
        return loop
    
    def parse_while_loop(self, condition: str, location: SourceLocation) -> WhileLoop:
        """Parse a while loop."""
        loop = WhileLoop(node_type=NodeType.WHILE_LOOP, 
            condition=self.parse_expression(condition),
            location=location
        )
        
        # Parse loop body  
        self.current_line += 1
        indent = self.get_indent_level(self.current_line)
        
        while self.current_line < len(self.lines):
            line = self.lines[self.current_line]
            current_indent = self.get_indent_level(self.current_line)
            
            if current_indent <= indent and line.strip():
                self.current_line -= 1
                break
            
            line_content = line.strip()
            if line_content:
                node = self.parse_line(line_content)
                if node:
                    loop.body.append(node)
            
            self.current_line += 1
        
        return loop
    
    def parse_expression(self, expr: str) -> ASTNode:
        """Parse an expression (numbers, strings, operations, etc.)."""
        expr = expr.strip()
        
        # Try to parse as number
        try:
            if '.' in expr:
                value = float(expr)
            else:
                value = int(expr)
            return Literal(node_type=NodeType.STRING, value=value, literal_type=NodeType.NUMBER)
        except ValueError:
            pass
        
        # Try to parse as string literal
        if (expr.startswith('"') and expr.endswith('"')) or \
           (expr.startswith("'") and expr.endswith("'")):
            return Literal(node_type=NodeType.STRING, value=expr[1:-1], literal_type=NodeType.STRING)
        
        # Try to parse as boolean
        if expr.lower() in ('true', 'yes'):
            return Literal(node_type=NodeType.STRING, value=True, literal_type=NodeType.BOOLEAN)
        if expr.lower() in ('false', 'no'):
            return Literal(node_type=NodeType.STRING, value=False, literal_type=NodeType.BOOLEAN)
        
        # Try to parse as operation
        for pattern in self.patterns['operation']:
            match = re.search(pattern, expr.lower())
            if match:
                left, right = match.groups()
                operator = self.extract_operator(pattern)
                return BinaryOp(node_type=NodeType.BINARY_OP, 
                    operator=operator,
                    left=self.parse_expression(left.strip()),
                    right=self.parse_expression(right.strip())
                )
        
        # Default: treat as variable reference or literal intent
        return Literal(node_type=NodeType.STRING, value=expr, literal_type=NodeType.STRING, 
                      metadata={'intent': expr})
    
    def parse_parameters(self, params_str: str) -> List[str]:
        """Parse parameter list from natural language."""
        # Split by common separators
        params = re.split(r',| and ', params_str)
        return [p.strip() for p in params if p.strip()]
    
    def get_indent_level(self, line_num: int) -> int:
        """Get the indentation level of a line."""
        if line_num >= len(self.lines):
            return 0
        line = self.lines[line_num]
        return len(line) - len(line.lstrip())
    
    def extract_operator(self, pattern: str) -> str:
        """Extract the operator from a pattern."""
        if 'add' in pattern:
            return '+'
        elif 'subtract' in pattern:
            return '-'
        elif 'multiply' in pattern:
            return '*'
        elif 'divide' in pattern:
            return '/'
        return '+'
