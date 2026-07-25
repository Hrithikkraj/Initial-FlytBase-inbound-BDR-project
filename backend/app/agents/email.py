from app.services.llm import LLMService


class EmailAgent:

    def __init__(self):
        self.llm = LLMService()

    def generate_email(self, lead, research, personalization):

        prompt = f"""
You are an Enterprise BDR at FlytBase.

Write a short cold email.

Lead:

{lead}

Research:

{research}

Personalization:

{personalization}

Rules:

- Subject line
- Under 150 words
- Mention ONE relevant business challenge
- Explain how FlytBase helps
- End with a meeting request

Return JSON:

{{
    "subject":"",
    "email":""
}}
"""

        return self.llm.generate_json(prompt)