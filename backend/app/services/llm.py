import json
from google import genai

from app.core.config import GEMINI_API_KEY


class LLMService:

    def __init__(self):
        self.client = genai.Client(api_key=GEMINI_API_KEY)
        
    def generate_json(self, prompt):

        response = self.client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt,
        )

        text = response.text.strip()

        if text.startswith("```json"):
            text = text[7:]

        if text.startswith("```"):
            text = text[3:]

        if text.endswith("```"):
            text = text[:-3]

        import json

        return json.loads(text.strip())

    def summarize_research(self, search_results):

        prompt = f"""
You are a Senior Enterprise BDR at FlytBase.

Analyze the company research below.

Return ONLY valid JSON in the following format.

{{
  "company_summary": "",
  "industry": "",
  "leadership": [],
  "recent_news": [],
  "budget_signals": [],
  "operational_priorities": [],
  "recommendation": ""
}}

Research:
{search_results}
"""

        response = self.client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt,
        )

        text = response.text.strip()

        # Remove markdown code fences if Gemini adds them
        if text.startswith("```json"):
            text = text[len("```json"):]

        if text.startswith("```"):
            text = text[len("```"):]

        if text.endswith("```"):
            text = text[:-3]

        return json.loads(text.strip())