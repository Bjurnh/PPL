# Pseudo-code to Python Translator

A complete translator system that converts structured pseudo-code into valid, idiomatic Python code. This project demonstrates concepts from language design, syntax and semantics, and basic compiler construction.

## Features

- **Lexical Analysis**: Tokenizes pseudo-code input
- **Syntax Parsing**: Builds Abstract Syntax Tree (AST) from tokens
- **Code Generation**: Converts AST to properly formatted Python code
- **Error Detection**: Comprehensive syntax error detection and reporting
- **Nested Structures**: Supports nested IF statements and FOR loops

## Supported Pseudo-code Syntax

### Variable Assignment
```
SET x TO 10
SET sum TO a + b
```

### Arithmetic Expressions
```
SET result TO a + b * c
SET diff TO x - y
```

### Conditionals
```
IF x < y THEN
    DISPLAY "smaller"
ELSE
    DISPLAY "bigger"
ENDIF
```

### Loops
```
FOR i FROM 1 TO n DO
    DISPLAY i
ENDFOR
```

### Output Statement
```
DISPLAY x
DISPLAY "Hello, World!"
```

### Program Structure
```
START
    ... statements ...
END
```

## Project Structure

```
PPL PIT/
├── lexer.py              # Tokenizes pseudo-code input
├── parser.py             # Parses tokens into AST
├── translator.py         # Converts AST to Python code
├── error_handler.py      # Error detection and reporting
├── main.py              # Main entry point
├── test_translator.py   # Test suite
├── test1.txt            # Test case 1: Basic assignment
├── test2.txt            # Test case 2: FOR loop
├── test3.txt            # Test case 3: Error case
├── test4.txt            # Test case 4: IF-ELSE
├── test5.txt            # Test case 5: IF-ELSE comparison
└── README.md            # This file
```

## Usage

### Command Line

Translate a pseudo-code file:
```bash
python main.py input.txt
```

Read from stdin:
```bash
python main.py
```

### Python API

```python
from main import translate_pseudocode

pseudocode = """
START
SET a TO 3
SET b TO 6
SET sum TO a + b
DISPLAY sum
END
"""

python_code = translate_pseudocode(pseudocode)
print(python_code)
```

## Example Translations

### Example 1: Basic Assignment

**Input:**
```
START
SET a TO 3
SET b TO 6
SET sum TO a + b
DISPLAY sum
END
```

**Output:**
```python
a = 3
b = 6
sum = a + b
print(sum)
```

### Example 2: FOR Loop

**Input:**
```
START
SET n TO 5
FOR i FROM 1 TO n DO
    DISPLAY i
ENDFOR
END
```

**Output:**
```python
n = 5
for i in range(1, n + 1):
    print(i)
```

### Example 3: IF-ELSE

**Input:**
```
START
SET x TO 10
IF x < 5 THEN
    DISPLAY "small"
ELSE
    DISPLAY "big"
ENDIF
END
```

**Output:**
```python
x = 10
if x < 5:
    print("small")
else:
    print("big")
```

## Error Detection

The translator detects various syntax errors:

- Missing `ENDIF` before `END`
- Missing `ENDFOR` before `END`
- Missing `END` statement
- Missing `START` statement
- Unexpected tokens
- Invalid block nesting

**Example Error:**
```
START
SET x TO 10
IF x < 5 THEN
    DISPLAY "small"
END
```

**Error Output:**
```
Syntax Error: Missing ENDIF before END.
```

## Running Tests

Run the test suite:
```bash
python test_translator.py
```

The test suite includes:
- Basic assignment and arithmetic
- FOR loops
- IF-ELSE statements
- Error detection cases

## Architecture

The translator follows a classic compiler architecture:

1. **Lexer** (`lexer.py`): Breaks input into tokens
2. **Parser** (`parser.py`): Builds Abstract Syntax Tree from tokens
3. **Translator** (`translator.py`): Converts AST to Python code
4. **Error Handler** (`error_handler.py`): Detects and reports syntax errors

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only standard library)

## Educational Value

This project demonstrates:
- **Lexical Analysis**: Tokenization of source code
- **Syntax Analysis**: Parsing and AST construction
- **Semantic Analysis**: Expression evaluation and type handling
- **Code Generation**: Target language code generation
- **Error Handling**: Syntax error detection and reporting

## License

This project is created for educational purposes as part of Principles of Programming Languages coursework.

