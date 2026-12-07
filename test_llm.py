import json
from llm_client import LLMClient

llm = LLMClient()

prompt = """
Return a valid JSON object containing:
- status: "success"
- explanation: a short definition of machine learning.
"""

response = llm.generate(prompt)

result = json.loads(response)

print("Model:", llm.model)
print(json.dumps(result, indent=2))