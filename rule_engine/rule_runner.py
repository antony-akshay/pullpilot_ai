from rule_engine.ast_rules import check_function_naming
import re

def run_rules_on_code(source, rules):
    all_violations = []

    for rule in rules:
        rule_name = rule["name"]

        if rule_name == "snake_case_functions":
            violations = check_function_naming(source, rule["pattern"])
            all_violations.extend(format_violations(violations, rule))

        elif rule_name == "no_print_statements":
            violations = check_no_prints(source)
            all_violations.extend(format_violations(violations, rule))

    return all_violations


def check_no_prints(source):
    violations = []
    for i, line in enumerate(source.splitlines(), 1):
        if "print(" in line:
            violations.append({"type": "no_print", "message": "Avoid print statements", "line": i})
    return violations


def format_violations(violations, rule):
    return [{
        "rule_id": rule["id"],
        "rule_name": rule["name"],
        "severity": rule["severity"],
        "description": rule["description"],
        "line": v["line"],
        "message": v["message"]
    } for v in violations]
