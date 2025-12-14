"""
Lexer module for tokenizing pseudo-code input.
Breaks down the input text into tokens that can be parsed.
"""

from enum import Enum
from typing import List, Tuple, Optional


class TokenType(Enum):
    """Enumeration of all token types in the pseudo-code language."""
    START = "START"
    END = "END"
    SET = "SET"
    TO = "TO"
    IF = "IF"
    THEN = "THEN"
    ELSE = "ELSE"
    ENDIF = "ENDIF"
    FOR = "FOR"
    FROM = "FROM"
    DO = "DO"
    ENDFOR = "ENDFOR"
    DISPLAY = "DISPLAY"
    IDENTIFIER = "IDENTIFIER"
    NUMBER = "NUMBER"
    STRING = "STRING"
    OPERATOR = "OPERATOR"
    COMPARISON = "COMPARISON"
    NEWLINE = "NEWLINE"
    EOF = "EOF"


class Token:
    """Represents a single token with type and value."""
    
    def __init__(self, token_type: TokenType, value: str, line: int = 1):
        self.type = token_type
        self.value = value
        self.line = line
    
    def __repr__(self):
        return f"Token({self.type.name}, {self.value!r}, line={self.line})"


class Lexer:
    """Tokenizes pseudo-code input into a stream of tokens."""
    
    # Keywords mapping
    KEYWORDS = {
        'START': TokenType.START,
        'END': TokenType.END,
        'SET': TokenType.SET,
        'TO': TokenType.TO,
        'IF': TokenType.IF,
        'THEN': TokenType.THEN,
        'ELSE': TokenType.ELSE,
        'ENDIF': TokenType.ENDIF,
        'FOR': TokenType.FOR,
        'FROM': TokenType.FROM,
        'DO': TokenType.DO,
        'ENDFOR': TokenType.ENDFOR,
        'DISPLAY': TokenType.DISPLAY,
    }
    
    # Operators
    OPERATORS = ['+', '-', '*', '/', '%']
    
    # Comparison operators
    COMPARISONS = ['<', '>', '<=', '>=', '==', '!=']
    
    def __init__(self, text: str):
        self.text = text
        self.pos = 0
        self.line = 1
        self.tokens: List[Token] = []
    
    def current_char(self) -> Optional[str]:
        """Get the current character, or None if at end of input."""
        if self.pos >= len(self.text):
            return None
        return self.text[self.pos]
    
    def peek_char(self, offset: int = 1) -> Optional[str]:
        """Peek ahead at a character without advancing position."""
        peek_pos = self.pos + offset
        if peek_pos >= len(self.text):
            return None
        return self.text[peek_pos]
    
    def advance(self) -> Optional[str]:
        """Advance position and return the character."""
        if self.pos >= len(self.text):
            return None
        char = self.text[self.pos]
        self.pos += 1
        if char == '\n':
            self.line += 1
        return char
    
    def skip_whitespace(self):
        """Skip whitespace characters (except newlines which are tokens)."""
        while self.current_char() and self.current_char() in ' \t\r':
            self.advance()
    
    def read_number(self) -> str:
        """Read a number (integer or float)."""
        num_str = ''
        while self.current_char() and (self.current_char().isdigit() or self.current_char() == '.'):
            num_str += self.advance()
        return num_str
    
    def read_string(self) -> str:
        """Read a string literal (enclosed in quotes)."""
        quote_char = self.advance()  # Skip opening quote
        string_value = ''
        while self.current_char() and self.current_char() != quote_char:
            if self.current_char() == '\\':
                self.advance()  # Skip escape character
                if self.current_char():
                    string_value += self.advance()
            else:
                string_value += self.advance()
        
        if self.current_char() == quote_char:
            self.advance()  # Skip closing quote
        else:
            raise Exception(f"Unterminated string at line {self.line}")
        
        return string_value
    
    def read_identifier(self) -> str:
        """Read an identifier (variable name or keyword)."""
        identifier = ''
        while self.current_char() and (self.current_char().isalnum() or self.current_char() == '_'):
            identifier += self.advance()
        return identifier
    
    def read_comparison(self) -> str:
        """Read a comparison operator (may be 1 or 2 characters)."""
        first = self.advance()
        if first in ['<', '>', '!'] and self.current_char() == '=':
            return first + self.advance()
        return first
    
    def tokenize(self) -> List[Token]:
        """Main tokenization method. Returns list of tokens."""
        self.pos = 0
        self.line = 1
        self.tokens = []
        
        while self.pos < len(self.text):
            self.skip_whitespace()
            
            if not self.current_char():
                break
            
            char = self.current_char()
            
            # Handle newlines
            if char == '\n':
                self.tokens.append(Token(TokenType.NEWLINE, '\n', self.line))
                self.advance()
                continue
            
            # Handle numbers
            if char.isdigit():
                num_str = self.read_number()
                self.tokens.append(Token(TokenType.NUMBER, num_str, self.line))
                continue
            
            # Handle strings
            if char in ['"', "'"]:
                string_value = self.read_string()
                self.tokens.append(Token(TokenType.STRING, string_value, self.line))
                continue
            
            # Handle comparison operators (check before single char operators)
            if char in ['<', '>', '!']:
                comp_op = self.read_comparison()
                self.tokens.append(Token(TokenType.COMPARISON, comp_op, self.line))
                continue
            
            # Handle operators
            if char in self.OPERATORS:
                self.tokens.append(Token(TokenType.OPERATOR, self.advance(), self.line))
                continue
            
            # Handle identifiers and keywords
            if char.isalpha() or char == '_':
                identifier = self.read_identifier()
                token_type = self.KEYWORDS.get(identifier.upper(), TokenType.IDENTIFIER)
                self.tokens.append(Token(token_type, identifier, self.line))
                continue
            
            # Unknown character
            raise Exception(f"Unexpected character '{char}' at line {self.line}")
        
        # Add EOF token
        self.tokens.append(Token(TokenType.EOF, '', self.line))
        return self.tokens

