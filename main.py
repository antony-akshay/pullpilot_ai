from rule_engine.rule_checker import fetch_rules
from rule_engine.rule_runner import run_rules_on_code

if __name__ == "__main__":
    with open("tests/sample_code.py", "r") as f:
        source = f.read()

    rules = fetch_rules(language="python")
    results = run_rules_on_code(source, rules)

    print("Rule Violations:")
    for r in results:
        print(f"{r['rule_name']} (line {r['line']}): {r['message']}")
