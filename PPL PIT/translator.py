"""
Translator module for converting AST nodes to Python code.
Handles proper indentation and Python syntax generation.
"""

from typing import Union
from parser import (
    ASTNode, ProgramNode, AssignmentNode, ExpressionNode,
    IfNode, ForNode, DisplayNode
)


class Translator:
    """Translates AST nodes into Python code."""
    
    def __init__(self):
        self.indent_level = 0
        self.indent_string = "    "  # 4 spaces
    
    def translate(self, node: ASTNode) -> str:
        """Main translation method. Converts AST to Python code."""
        self.indent_level = 0
        return self.translate_node(node)
    
    def translate_node(self, node: ASTNode) -> str:
        """Translate a single AST node based on its type."""
        if isinstance(node, ProgramNode):
            return self.translate_program(node)
        elif isinstance(node, AssignmentNode):
            return self.translate_assignment(node)
        elif isinstance(node, ExpressionNode):
            return self.translate_expression(node)
        elif isinstance(node, IfNode):
            return self.translate_if(node)
        elif isinstance(node, ForNode):
            return self.translate_for(node)
        elif isinstance(node, DisplayNode):
            return self.translate_display(node)
        else:
            raise ValueError(f"Unknown node type: {type(node)}")
    
    def translate_program(self, node: ProgramNode) -> str:
        """Translate program node (list of statements)."""
        lines = []
        for statement in node.statements:
            code = self.translate_node(statement)
            lines.append(code)
        return "\n".join(lines)
    
    def translate_assignment(self, node: AssignmentNode) -> str:
        """Translate assignment: SET x TO value -> x = value"""
        value_code = self.translate_expression(node.value)
        return f"{node.variable} = {value_code}"
    
    def translate_expression(self, node: ExpressionNode) -> str:
        """Translate expression node to Python expression."""
        # If it's a simple value (no operator)
        if node.operator is None:
            return self.translate_value(node.left)
        
        # Binary expression
        left_code = self.translate_value(node.left)
        right_code = self.translate_value(node.right)
        
        # Map comparison operators
        operator_map = {
            '<': '<',
            '>': '>',
            '<=': '<=',
            '>=': '>=',
            '==': '==',
            '!=': '!=',
            '+': '+',
            '-': '-',
            '*': '*',
            '/': '/',
            '%': '%'
        }
        
        python_op = operator_map.get(node.operator, node.operator)
        return f"{left_code} {python_op} {right_code}"
    
    def translate_value(self, value: Union[ASTNode, str, int, float]) -> str:
        """Translate a value (could be AST node or primitive)."""
        if isinstance(value, ASTNode):
            return self.translate_expression(value)
        elif isinstance(value, str):
            # Check if it's a string literal (already has quotes) or identifier
            if value.startswith('"') or value.startswith("'"):
                return value
            # Check if it's a number as string
            try:
                float(value)
                return value
            except ValueError:
                # It's an identifier (variable name)
                return value
        elif isinstance(value, (int, float)):
            return str(value)
        else:
            return str(value)
    
    def translate_if(self, node: IfNode) -> str:
        """Translate IF-THEN-ELSE-ENDIF to Python if-else."""
        lines = []
        
        # Translate condition
        condition_code = self.translate_expression(node.condition)
        
        # IF line
        lines.append(f"if {condition_code}:")
        
        # THEN block
        self.indent_level += 1
        for statement in node.then_block:
            stmt_code = self.translate_node(statement)
            # Add indentation to each line of the statement
            indented = self.indent(stmt_code)
            lines.append(indented)
        self.indent_level -= 1
        
        # ELSE block (if present)
        if node.else_block:
            lines.append("else:")
            self.indent_level += 1
            for statement in node.else_block:
                stmt_code = self.translate_node(statement)
                indented = self.indent(stmt_code)
                lines.append(indented)
            self.indent_level -= 1
        
        return "\n".join(lines)
    
    def translate_for(self, node: ForNode) -> str:
        """Translate FOR loop to Python for loop with range."""
        lines = []
        
        # Translate start and end values
        start_code = self.translate_value(node.start)
        end_code = self.translate_value(node.end)
        
        # Convert to Python range (FOR ... TO is inclusive, Python range is exclusive)
        # So we need end + 1
        # Check if end is a simple number
        if isinstance(node.end, ExpressionNode) and node.end.operator is None:
            if isinstance(node.end.left, (int, float)):
                end_value = int(node.end.left) + 1
                range_code = f"range({start_code}, {end_value})"
            elif isinstance(node.end.left, str) and node.end.left.replace('.', '').replace('-', '').isdigit():
                end_value = int(float(node.end.left)) + 1
                range_code = f"range({start_code}, {end_value})"
            else:
                # It's a variable or expression
                range_code = f"range({start_code}, {end_code} + 1)"
        else:
            # It's a complex expression
            range_code = f"range({start_code}, {end_code} + 1)"
        
        # FOR line
        lines.append(f"for {node.variable} in {range_code}:")
        
        # Loop body
        self.indent_level += 1
        for statement in node.body:
            stmt_code = self.translate_node(statement)
            indented = self.indent(stmt_code)
            lines.append(indented)
        self.indent_level -= 1
        
        return "\n".join(lines)
    
    def translate_display(self, node: DisplayNode) -> str:
        """Translate DISPLAY to Python print statement."""
        value_code = self.translate_value(node.value)
        return f"print({value_code})"
    
    def indent(self, code: str) -> str:
        """Add indentation to a code block (handles multi-line)."""
        indent = self.indent_string * self.indent_level
        lines = code.split('\n')
        indented_lines = [indent + line for line in lines]
        return '\n'.join(indented_lines)

