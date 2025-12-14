"""
Parser module for building an Abstract Syntax Tree (AST) from tokens.
"""

from typing import List, Optional, Union, Dict, Any
from lexer import Token, TokenType, Lexer
from error_handler import ErrorHandler, PseudoCodeSyntaxError


class ASTNode:
    """Base class for all AST nodes."""
    pass


class ProgramNode(ASTNode):
    """Represents the entire program (START ... END)."""
    
    def __init__(self, statements: List[ASTNode]):
        self.statements = statements
    
    def __repr__(self):
        return f"Program({self.statements})"


class AssignmentNode(ASTNode):
    """Represents variable assignment: SET x TO value."""
    
    def __init__(self, variable: str, value: ASTNode):
        self.variable = variable
        self.value = value
    
    def __repr__(self):
        return f"Assignment({self.variable}, {self.value})"


class ExpressionNode(ASTNode):
    """Represents an expression (arithmetic, comparison, etc.)."""
    
    def __init__(self, left: Union[ASTNode, str, int, float], 
                 operator: Optional[str] = None, 
                 right: Optional[Union[ASTNode, str, int, float]] = None):
        self.left = left
        self.operator = operator
        self.right = right
    
    def __repr__(self):
        if self.operator:
            return f"Expression({self.left}, {self.operator}, {self.right})"
        return f"Expression({self.left})"


class IfNode(ASTNode):
    """Represents an IF-THEN-ELSE-ENDIF block."""
    
    def __init__(self, condition: ExpressionNode, 
                 then_block: List[ASTNode],
                 else_block: Optional[List[ASTNode]] = None):
        self.condition = condition
        self.then_block = then_block
        self.else_block = else_block
    
    def __repr__(self):
        return f"If({self.condition}, then={self.then_block}, else={self.else_block})"


class ForNode(ASTNode):
    """Represents a FOR loop: FOR i FROM start TO end DO ... ENDFOR."""
    
    def __init__(self, variable: str, start: Union[ASTNode, str, int], 
                 end: Union[ASTNode, str, int], body: List[ASTNode]):
        self.variable = variable
        self.start = start
        self.end = end
        self.body = body
    
    def __repr__(self):
        return f"For({self.variable}, {self.start}, {self.end}, {self.body})"


class DisplayNode(ASTNode):
    """Represents a DISPLAY statement."""
    
    def __init__(self, value: Union[ASTNode, str, int, float]):
        self.value = value
    
    def __repr__(self):
        return f"Display({self.value})"


class Parser:
    """Parses tokens into an Abstract Syntax Tree."""
    
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0
        self.error_handler = ErrorHandler()
    
    def current_token(self) -> Token:
        """Get the current token."""
        if self.pos >= len(self.tokens):
            return self.tokens[-1] if self.tokens else Token(TokenType.EOF, '')
        return self.tokens[self.pos]
    
    def peek_token(self, offset: int = 1) -> Token:
        """Peek ahead at a token without advancing."""
        peek_pos = self.pos + offset
        if peek_pos >= len(self.tokens):
            return self.tokens[-1] if self.tokens else Token(TokenType.EOF, '')
        return self.tokens[peek_pos]
    
    def advance(self) -> Token:
        """Advance to the next token."""
        if self.pos < len(self.tokens):
            self.pos += 1
        return self.current_token()
    
    def expect(self, token_type: TokenType, error_message: Optional[str] = None) -> Token:
        """Expect a specific token type, raise error if not found."""
        token = self.current_token()
        if token.type != token_type:
            if error_message:
                raise self.error_handler.unexpected_token_error(
                    token.value, error_message, token.line
                )
            raise self.error_handler.unexpected_token_error(
                token.value, token_type.name, token.line
            )
        self.advance()
        return token
    
    def skip_newlines(self):
        """Skip newline tokens."""
        while self.current_token().type == TokenType.NEWLINE:
            self.advance()
    
    def parse(self) -> ProgramNode:
        """Main parsing method. Returns the root ProgramNode."""
        self.skip_newlines()
        
        # Program must start with START
        if self.current_token().type != TokenType.START:
            raise self.error_handler.missing_start_error()
        
        self.advance()  # Skip START
        self.skip_newlines()
        
        # Parse all statements until END
        statements = []
        while self.current_token().type != TokenType.END:
            if self.current_token().type == TokenType.EOF:
                raise self.error_handler.missing_end_error(self.current_token().line)
            
            statement = self.parse_statement()
            if statement:
                statements.append(statement)
            
            self.skip_newlines()
        
        # Expect END
        self.expect(TokenType.END)
        
        return ProgramNode(statements)
    
    def parse_statement(self) -> Optional[ASTNode]:
        """Parse a single statement."""
        self.skip_newlines()
        token = self.current_token()
        
        if token.type == TokenType.SET:
            return self.parse_assignment()
        elif token.type == TokenType.IF:
            return self.parse_if()
        elif token.type == TokenType.FOR:
            return self.parse_for()
        elif token.type == TokenType.DISPLAY:
            return self.parse_display()
        elif token.type == TokenType.END:
            return None  # End of program
        else:
            raise self.error_handler.unexpected_token_error(
                token.value, "SET, IF, FOR, DISPLAY, or END", token.line
            )
    
    def parse_assignment(self) -> AssignmentNode:
        """Parse: SET variable TO expression"""
        self.expect(TokenType.SET)
        var_token = self.expect(TokenType.IDENTIFIER, "variable name")
        variable = var_token.value
        self.expect(TokenType.TO)
        value = self.parse_expression()
        return AssignmentNode(variable, value)
    
    def parse_expression(self) -> ASTNode:
        """Parse an expression (handles precedence: comparison, then arithmetic)."""
        return self.parse_comparison()
    
    def parse_comparison(self) -> ASTNode:
        """Parse comparison expressions (e.g., x < y)."""
        left = self.parse_arithmetic()
        
        if self.current_token().type == TokenType.COMPARISON:
            operator = self.current_token().value
            self.advance()
            right = self.parse_arithmetic()
            return ExpressionNode(left, operator, right)
        
        return left
    
    def parse_arithmetic(self) -> ASTNode:
        """Parse arithmetic expressions (handles +, -, *, /)."""
        left = self.parse_term()
        
        while self.current_token().type == TokenType.OPERATOR and \
              self.current_token().value in ['+', '-']:
            operator = self.current_token().value
            self.advance()
            right = self.parse_term()
            left = ExpressionNode(left, operator, right)
        
        return left
    
    def parse_term(self) -> ASTNode:
        """Parse terms (handles *, /, %)."""
        left = self.parse_factor()
        
        while self.current_token().type == TokenType.OPERATOR and \
              self.current_token().value in ['*', '/', '%']:
            operator = self.current_token().value
            self.advance()
            right = self.parse_factor()
            left = ExpressionNode(left, operator, right)
        
        return left
    
    def parse_factor(self) -> ASTNode:
        """Parse factors (numbers, identifiers, strings, parenthesized expressions)."""
        token = self.current_token()
        
        if token.type == TokenType.NUMBER:
            self.advance()
            # Try to parse as int, fallback to float
            try:
                value = int(token.value)
            except ValueError:
                value = float(token.value)
            return ExpressionNode(value)
        
        elif token.type == TokenType.IDENTIFIER:
            self.advance()
            return ExpressionNode(token.value)
        
        elif token.type == TokenType.STRING:
            self.advance()
            # Store string with quotes for proper Python output
            return ExpressionNode(f'"{token.value}"')
        
        else:
            raise self.error_handler.unexpected_token_error(
                token.value, "number, identifier, or string", token.line
            )
    
    def parse_if(self) -> IfNode:
        """Parse: IF condition THEN ... [ELSE ...] ENDIF"""
        self.expect(TokenType.IF)
        condition = self.parse_expression()
        self.expect(TokenType.THEN)
        self.skip_newlines()
        
        # Parse THEN block
        then_block = []
        while self.current_token().type not in [TokenType.ELSE, TokenType.ENDIF]:
            if self.current_token().type == TokenType.END:
                raise self.error_handler.missing_endif_error(self.current_token().line)
            statement = self.parse_statement()
            if statement:
                then_block.append(statement)
            self.skip_newlines()
        
        # Check for ELSE block
        else_block = None
        if self.current_token().type == TokenType.ELSE:
            self.advance()
            self.skip_newlines()
            else_block = []
            while self.current_token().type != TokenType.ENDIF:
                if self.current_token().type == TokenType.END:
                    raise self.error_handler.missing_endif_error(self.current_token().line)
                statement = self.parse_statement()
                if statement:
                    else_block.append(statement)
                self.skip_newlines()
        
        self.expect(TokenType.ENDIF)
        return IfNode(condition, then_block, else_block)
    
    def parse_for(self) -> ForNode:
        """Parse: FOR variable FROM start TO end DO ... ENDFOR"""
        self.expect(TokenType.FOR)
        var_token = self.expect(TokenType.IDENTIFIER, "loop variable")
        variable = var_token.value
        self.expect(TokenType.FROM)
        start = self.parse_expression()
        self.expect(TokenType.TO)
        end = self.parse_expression()
        self.expect(TokenType.DO)
        self.skip_newlines()
        
        # Parse loop body
        body = []
        while self.current_token().type != TokenType.ENDFOR:
            if self.current_token().type == TokenType.END:
                raise self.error_handler.missing_endfor_error(self.current_token().line)
            statement = self.parse_statement()
            if statement:
                body.append(statement)
            self.skip_newlines()
        
        self.expect(TokenType.ENDFOR)
        return ForNode(variable, start, end, body)
    
    def parse_display(self) -> DisplayNode:
        """Parse: DISPLAY expression"""
        self.expect(TokenType.DISPLAY)
        value = self.parse_expression()
        return DisplayNode(value)

