"""
Main program for the Pseudo-code to Python Translator.
Reads pseudo-code input and converts it to Python code.
"""

import sys
from lexer import Lexer
from parser import Parser
from translator import Translator
from error_handler import PseudoCodeSyntaxError


def translate_pseudocode(pseudocode: str) -> str:
    """
    Translate pseudo-code to Python code.
    
    Args:
        pseudocode: The pseudo-code input as a string
        
    Returns:
        Python code as a string
        
    Raises:
        PseudoCodeSyntaxError: If the pseudo-code has syntax errors
    """
    try:
        # Step 1: Tokenize the input
        lexer = Lexer(pseudocode)
        tokens = lexer.tokenize()
        
        # Step 2: Parse tokens into AST
        parser = Parser(tokens)
        ast = parser.parse()
        
        # Step 3: Translate AST to Python
        translator = Translator()
        python_code = translator.translate(ast)
        
        return python_code
    
    except PseudoCodeSyntaxError as e:
        # Re-raise syntax errors with proper formatting
        raise e
    except Exception as e:
        # Handle any other unexpected errors
        raise PseudoCodeSyntaxError(f"Translation error: {str(e)}")


def main():
    """Main entry point for the translator."""
    if len(sys.argv) > 1:
        # Read from file
        input_file = sys.argv[1]
        try:
            with open(input_file, 'r', encoding='utf-8') as f:
                pseudocode = f.read()
        except FileNotFoundError:
            print(f"Error: File '{input_file}' not found.", file=sys.stderr)
            sys.exit(1)
        except Exception as e:
            print(f"Error reading file: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        # Read from stdin
        print("Enter pseudo-code (end with Ctrl+D or Ctrl+Z):")
        pseudocode = sys.stdin.read()
    
    try:
        python_code = translate_pseudocode(pseudocode)
        print(python_code)
    except PseudoCodeSyntaxError as e:
        print(str(e), file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

