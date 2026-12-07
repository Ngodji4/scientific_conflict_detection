import os
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv

#load_dotenv(Path(__file__).resolve().parent / ".env")
load_dotenv(
    Path(__file__).resolve().parent / ".env",
    override=True
)

class LLMClient:

    def __init__(self):
        self.model = os.environ["LLM_MODEL"]

        self.client = OpenAI(
            api_key=os.environ["LLM_API_KEY"],
            base_url=os.environ["LLM_BASE_URL"],
            timeout=120.0
        )

    def generate(self, prompt):

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0,
            response_format={"type": "json_object"}
        )

        return response.choices[0].message.content