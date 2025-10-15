"""
MayLang Lexer - Tokenizes natural language code

This lexer is simplified as MayLang works with natural language.
"""

from typing import List, Iterator
from enum import Enum, auto
from dataclasses import dataclass


class TokenType(Enum):
    """Types of tokens in MayLang."""
    # Keywords
    CREATE = auto()
    FUNCTION = auto()
    CALLED = auto()
    THAT = auto()
    TAKES = auto()
    RETURNS = auto()
    IF = auto()
    WHEN = auto()
    OTHERWISE = auto()
    ELSE = auto()
    FOR = auto()
    EACH = auto()
    IN = auto()
    WHILE = auto()
    PRINT = auto()
    SET = auto()
    TO = auto()
    
    # Identifiers and literals
    IDENTIFIER = auto()
    STRING = auto()
    NUMBER = auto()
    
    # Structural
    NEWLINE = auto()
    INDENT = auto()
    DEDENT = auto()
    EOF = auto()
    
    # Misc
    COLON = auto()
    COMMA = auto()


@dataclass
class Token:
    """A single token in the source code."""
    type: TokenType
    value: str
    line: int
    column: int


class Lexer:
    """
    Lexer for MayLang.
    
    Since MayLang is natural language, we keep tokenization simple.
    """
    
    def __init__(self):
        self.keywords = {
            'create': TokenType.CREATE,
            'function': TokenType.FUNCTION,
            'called': TokenType.CALLED,
            'named': TokenType.CALLED,
            'that': TokenType.THAT,
            'takes': TokenType.TAKES,
            'take': TokenType.TAKES,
            'returns': TokenType.RETURNS,
            'return': TokenType.RETURNS,
            'if': TokenType.IF,
            'when': TokenType.WHEN,
            'otherwise': TokenType.OTHERWISE,
            'else': TokenType.ELSE,
            'for': TokenType.FOR,
            'each': TokenType.EACH,
            'in': TokenType.IN,
            'while': TokenType.WHILE,
            'print': TokenType.PRINT,
            'set': TokenType.SET,
            'to': TokenType.TO,
        }
    
    def tokenize(self, source: str) -> List[Token]:
        """
        Tokenize source code into tokens.
        
        Args:
            source: Source code string
            
        Returns:
            List of tokens
        """
        tokens = []
        lines = source.split('\n')
        
        for line_num, line in enumerate(lines, start=1):
            if not line.strip():
                continue
            
            # Simple word-based tokenization
            words = line.split()
            col = 0
            
            for word in words:
                word_lower = word.lower().strip(',:')
                
                if word_lower in self.keywords:
                    tokens.append(Token(
                        type=self.keywords[word_lower],
                        value=word,
                        line=line_num,
                        column=col
                    ))
                elif word.strip('"\'').replace('.', '').replace('-', '').isdigit():
                    tokens.append(Token(
                        type=TokenType.NUMBER,
                        value=word,
                        line=line_num,
                        column=col
                    ))
                elif word.startswith('"') or word.startswith("'"):
                    tokens.append(Token(
                        type=TokenType.STRING,
                        value=word,
                        line=line_num,
                        column=col
                    ))
                else:
                    tokens.append(Token(
                        type=TokenType.IDENTIFIER,
                        value=word,
                        line=line_num,
                        column=col
                    ))
                
                col += len(word) + 1
            
            tokens.append(Token(
                type=TokenType.NEWLINE,
                value='\\n',
                line=line_num,
                column=col
            ))
        
        tokens.append(Token(
            type=TokenType.EOF,
            value='',
            line=len(lines) + 1,
            column=0
        ))
        
        return tokens
