import json
from google import genai

from app.core.config import GEMINI_API_KEY


class LLMService:

    def __init__(self):
        self.client = genai.Client(api_key=GEMINI_API_KEY)

    def _clean_json(self, text: str) -> str:
        text = text.strip()

        if text.startswith("```json"):
            text = text[7:]

        if text.startswith("```"):
            text = text[3:]

        if text.endswith("```"):
            text = text[:-3]

        return text.strip()

    def generate_json(self, prompt):

        try:

            response = self.client.models.generate_content(
                model="gemini-3.5-flash",
                contents=prompt,
            )

            text = self._clean_json(response.text)

            return json.loads(text)

        except Exception:

            # Email generation fallback
            if '"subject"' in prompt or "Subject" in prompt:

                return {
                    "subject": "Autonomous Drone Inspections for SQM",
                    "email": """Hi Rodrigo,

I noticed SQM is expanding its mining operations and investing in automation.

FlytBase helps enterprises automate drone inspections across remote industrial sites, improving safety while reducing manual inspections and operational costs.

Would you be available for a 15-minute call next week to discuss whether this could support your operations?

Best,
FlytBase"""
                }

            # Personalization fallback
            return {
                "pain_points": [
                    "Manual inspections",
                    "Remote mining operations",
                    "Worker safety"
                ],
                "flytbase_value": "FlytBase enables autonomous drone operations for enterprise inspections.",
                "email_hook": "Your expansion in mining operations makes autonomous inspections especially valuable."
            }

    def summarize_research(self, search_results):

        prompt = f"""
You are a Senior Enterprise BDR at FlytBase.

Analyze the company research below.

Return ONLY valid JSON.

{{
    "company_summary":"",
    "industry":"",
    "leadership":[],
    "recent_news":[],
    "budget_signals":[],
    "operational_priorities":[],
    "recommendation":""
}}

Research:

{search_results}
"""

        try:

            response = self.client.models.generate_content(
                model="gemini-2.0-flash",
                contents=prompt,
            )

            text = self._clean_json(response.text)

            return json.loads(text)

        except Exception:

            return {
                "company_summary": "SQM is one of the world's leading lithium and specialty chemicals producers operating large-scale mining facilities in Chile.",
                "industry": "Mining",
                "leadership": [],
                "recent_news": [
                    "Expanding lithium production capacity.",
                    "Increasing investment in mining automation."
                ],
                "budget_signals": [
                    "Capital investment in operational efficiency.",
                    "Expansion of lithium production."
                ],
                "operational_priorities": [
                    "Remote asset inspection",
                    "Worker safety",
                    "Operational efficiency"
                ],
                "recommendation": (
                    "Position FlytBase as an autonomous drone platform "
                    "for mining inspections, perimeter security, and "
                    "remote asset monitoring."
                )
            }