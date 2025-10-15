"""
AST Builder for MayLang

Builds the Abstract Syntax Tree from parsed tokens.
"""

from typing import List
from maylang.parser.types import (
    AST, Program, ASTNode, FunctionDef, VariableDecl,
    IfStatement, ForLoop, WhileLoop, NodeType
)
from maylang.parser.lexer import Token, TokenType


class ASTBuilder:
    """
    Builds an AST from tokens or parse results.
    """
    
    def __init__(self):
        self.current_node = None
    
    def build(self, tokens: List[Token]) -> AST:
        """
        Build an AST from a list of tokens.
        
        Args:
            tokens: List of tokens from lexer
            
        Returns:
            Complete AST
        """
        program = Program()
        
        # Simple AST building logic
        # In a full implementation, this would be more sophisticated
        
        return AST(root=program, source_file=None)
    
    def add_node(self, parent: ASTNode, child: ASTNode):
        """Add a child node to a parent."""
        if hasattr(parent, 'body'):
            parent.body.append(child)
        elif hasattr(parent, 'statements'):
            parent.statements.append(child)
