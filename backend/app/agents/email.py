from app.services.llm import LLMService


class EmailAgent:

    def __init__(self):
        self.llm = LLMService()

    def generate_email(self, lead, research, personalization):

        prompt = f"""
You are a Senior Enterprise BDR at FlytBase.

Write a highly personalized cold email.

Lead Information:
{lead}

Company Research:
{research}

Personalization Strategy:
{personalization}

Requirements:
- Return ONLY valid JSON.
- No markdown.
- No explanation.
- Subject under 10 words.
- Email under 150 words.
- Mention exactly one business challenge.
- Explain how FlytBase helps.
- End with a clear CTA asking for a 15-minute meeting.

Return this exact JSON format:

{{
    "subject": "",
    "email": ""
}}
"""

        return self.llm.generate_json(prompt)