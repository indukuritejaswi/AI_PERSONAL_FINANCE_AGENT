from backend.guardrails_config import validate_finance_question

print(validate_finance_question("How much did I spend?"))
print(validate_finance_question("Write a poem"))
