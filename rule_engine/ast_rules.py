import ast, re

def check_function_naming(source, pattern):
    tree = ast.parse(source)
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            if not re.match(pattern, node.name):
                violations.append({
                    "type": "function_naming",
                    "message": f"Function '{node.name}' does not follow naming convention",
                    "line": node.lineno,
                })
    return violations
