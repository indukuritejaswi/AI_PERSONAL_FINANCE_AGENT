from dotenv import load_dotenv
from langsmith import traceable

load_dotenv()

@traceable
def test_agent(question):
    return "LangSmith is working"

print(test_agent("Hello LangSmith"))