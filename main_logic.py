from rule_based import check_password_strength
from llm_model import evaluate_password_llm

def analyze_password(password):
    rule_result = check_password_strength(password)
    llm_result = evaluate_password_llm(password)

    return rule_result, llm_result