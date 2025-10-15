"""
AST (Abstract Syntax Tree) type definitions for MayLang
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional, Any, Dict


class NodeType(Enum):
    """Types of AST nodes"""
    
    # Program structure
    PROGRAM = "program"
    MODULE = "module"
    
    # Functions
    FUNCTION_DEF = "function_def"
    FUNCTION_CALL = "function_call"
    RETURN = "return"
    
    # Variables
    VARIABLE_DECL = "variable_decl"
    VARIABLE_REF = "variable_ref"
    ASSIGNMENT = "assignment"
    
    # Control flow
    IF_STATEMENT = "if_statement"
    WHILE_LOOP = "while_loop"
    FOR_LOOP = "for_loop"
    
    # Operations
    BINARY_OP = "binary_op"
    UNARY_OP = "unary_op"
    COMPARISON = "comparison"
    
    # Literals
    STRING = "string"
    NUMBER = "number"
    BOOLEAN = "boolean"
    NONE = "none"
    LIST = "list"
    DICT = "dict"
    
    # Classes
    CLASS_DEF = "class_def"
    OBJECT_CREATION = "object_creation"
    
    # Imports
    IMPORT = "import"
    
    # Error handling
    TRY_EXCEPT = "try_except"
    RAISE = "raise"


@dataclass
class SourceLocation:
    """Location in source code"""
    line: int
    column: int
    file: Optional[str] = None


@dataclass
class ASTNode:
    """Base class for all AST nodes"""
    node_type: NodeType
    location: Optional[SourceLocation] = None
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class Program(ASTNode):
    """Root node representing entire program"""
    statements: List[ASTNode] = field(default_factory=list)
    
    def __post_init__(self) -> None:
        self.node_type = NodeType.PROGRAM


@dataclass
class FunctionDef(ASTNode):
    """Function definition node"""
    name: str = ""
    parameters: List[str] = field(default_factory=list)
    body: List[ASTNode] = field(default_factory=list)
    return_type: Optional[str] = None
    docstring: Optional[str] = None
    
    def __post_init__(self) -> None:
        self.node_type = NodeType.FUNCTION_DEF


@dataclass
class VariableDecl(ASTNode):
    """Variable declaration"""
    name: str = ""
    value: Optional[ASTNode] = None
    type_hint: Optional[str] = None
    
    def __post_init__(self) -> None:
        self.node_type = NodeType.VARIABLE_DECL


@dataclass
class IfStatement(ASTNode):
    """If/else conditional statement"""
    condition: Optional[ASTNode] = None
    then_body: List[ASTNode] = field(default_factory=list)
    else_body: List[ASTNode] = field(default_factory=list)
    
    def __post_init__(self) -> None:
        self.node_type = NodeType.IF_STATEMENT


@dataclass
class ForLoop(ASTNode):
    """For loop statement"""
    variable: str = ""
    iterable: Optional[ASTNode] = None
    body: List[ASTNode] = field(default_factory=list)
    
    def __post_init__(self) -> None:
        self.node_type = NodeType.FOR_LOOP


@dataclass
class WhileLoop(ASTNode):
    """While loop statement"""
    condition: Optional[ASTNode] = None
    body: List[ASTNode] = field(default_factory=list)
    
    def __post_init__(self) -> None:
        self.node_type = NodeType.WHILE_LOOP


@dataclass
class BinaryOp(ASTNode):
    """Binary operation (e.g., a + b)"""
    operator: str = ""
    left: Optional[ASTNode] = None
    right: Optional[ASTNode] = None
    
    def __post_init__(self) -> None:
        self.node_type = NodeType.BINARY_OP


@dataclass
class Literal(ASTNode):
    """Literal value node"""
    value: Any = None
    literal_type: NodeType = NodeType.STRING
    
    def __post_init__(self) -> None:
        self.node_type = self.literal_type


@dataclass
class AST:
    """Complete Abstract Syntax Tree"""
    root: Program
    source_file: Optional[str] = None
    
    def __repr__(self) -> str:
        return f"AST(statements={len(self.root.statements)}, file={self.source_file})"
