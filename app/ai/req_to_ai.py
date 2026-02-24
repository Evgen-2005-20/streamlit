import os
from dotenv import load_dotenv
from google.genai import Client, types

load_dotenv()

API_KEY = os.getenv("GEMINI")

client = Client(api_key=API_KEY)


class GeminiReq:
    def __init__(self, model: str):
        self.model = model

    def get_response(self, text: str) -> str:
        response = client.models.generate_content(
            model=self.model,
            contents=text,
            config=types.GenerateContentConfig(
                max_output_tokens=250,
                temperature=0.7
            )
        )

        return response.text