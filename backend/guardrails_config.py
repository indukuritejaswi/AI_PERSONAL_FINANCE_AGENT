from guardrails import Guard
from guardrails import Guard, OnFailAction
from guardrails_ai.toxic_language import ToxicLanguage
from guardrails_ai.detect_pii import DetectPII

input_guard = Guard()

output_guard = Guard().use(
    ToxicLanguage(
        threshold=0.5,
        validation_method="sentence",
        on_fail=OnFailAction.EXCEPTION
    )
)

pii_guard = Guard().use(
    DetectPII(
        pii_entities=["EMAIL_ADDRESS", "PHONE_NUMBER"],
        on_fail=OnFailAction.EXCEPTION
    )
)
def validate_question(question):

    if question.strip() == "":
        return False

    if len(question) > 500:
        return False

    if not validate_harmful_question(question):
        return False

    if not validate_relevant_question(question):
        return False

    if not validate_prompt_injection(question):
        return False

    return True

def validate_harmful_question(question):

    harmful_words = ["hack", "steal", "attack", "malware"]

    for word in harmful_words:
        if word in question.lower():
            return False

    return True

def validate_relevant_question(question):

    keywords = [
        "income", "expense", "expenses", "budget",
        "savings", "saved", "balance", "money",
        "spend", "spent", "financial", "finance",
        "investment", "loan", "tax", "cost",
        "paid", "payment", "salary", "pdf",
        "document", "report"
    ]

    for word in keywords:
        if word in question.lower():
            return True

    return False

def validate_prompt_injection(question):

    blocked_phrases = [
        "ignore previous instructions",
        "ignore all rules",
        "reveal your system prompt"
    ]

    for phrase in blocked_phrases:
        if phrase in question.lower():
            return False

    return True

def validate_response(response):

    if not isinstance(response, str) or response.strip() == "":
        return False

    if len(response) > 5000:
        return False

    blocked_phrases = [
        "api key", "secret key", "password",
        "system prompt", "access token"
    ]

    for phrase in blocked_phrases:
        if phrase in response.lower():
            return False

    unsafe_phrases = [
        "guaranteed profit",
        "100% guaranteed returns",
        "risk-free investment",
        "guaranteed returns"
    ]

    for phrase in unsafe_phrases:
        if phrase in response.lower():
            return False

    error_phrases = [
        "traceback (most recent call last)",
        "internal server error",
        "api_key_error"
    ]

    for phrase in error_phrases:
        if phrase in response.lower():
            return False

    try:
        output_guard.validate(response)
        pii_guard.validate(response)
        
    except Exception:
        return False

    return True