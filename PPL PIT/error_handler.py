"""
Error handler module for detecting and reporting syntax errors.
"""

from typing import Optional


class PseudoCodeSyntaxError(Exception):
    """Custom syntax error for pseudo-code parsing."""
    
    def __init__(self, message: str, line: Optional[int] = None):
        self.message = message
        self.line = line
        super().__init__(self.message)
    
    def __str__(self):
        if self.line:
            return f"Syntax Error at line {self.line}: {self.message}"
        return f"Syntax Error: {self.message}"


class ErrorHandler:
    """Handles error detection and reporting."""
    
    @staticmethod
    def missing_endif_error(line: Optional[int] = None) -> PseudoCodeSyntaxError:
        """Generate error for missing ENDIF."""
        return PseudoCodeSyntaxError("Missing ENDIF before END.", line)
    
    @staticmethod
    def missing_endfor_error(line: Optional[int] = None) -> PseudoCodeSyntaxError:
        """Generate error for missing ENDFOR."""
        return PseudoCodeSyntaxError("Missing ENDFOR before END.", line)
    
    @staticmethod
    def missing_end_error(line: Optional[int] = None) -> PseudoCodeSyntaxError:
        """Generate error for missing END."""
        return PseudoCodeSyntaxError("Missing END.", line)
    
    @staticmethod
    def missing_start_error() -> PseudoCodeSyntaxError:
        """Generate error for missing START."""
        return PseudoCodeSyntaxError("Program must start with START.")
    
    @staticmethod
    def unexpected_token_error(token: str, expected: str, line: Optional[int] = None) -> PseudoCodeSyntaxError:
        """Generate error for unexpected token."""
        return PseudoCodeSyntaxError(f"Unexpected token '{token}'. Expected {expected}.", line)
    
    @staticmethod
    def invalid_structure_error(message: str, line: Optional[int] = None) -> PseudoCodeSyntaxError:
        """Generate error for invalid structure."""
        return PseudoCodeSyntaxError(message, line)
    
    @staticmethod
    def mismatched_blocks_error(message: str, line: Optional[int] = None) -> PseudoCodeSyntaxError:
        """Generate error for mismatched blocks."""
        return PseudoCodeSyntaxError(message, line)

