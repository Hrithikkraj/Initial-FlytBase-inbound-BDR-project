from app.services.llm import LLMService


class PersonalizationAgent:

    def __init__(self):
        self.llm = LLMService()

    def personalize(self, research):

        prompt = f"""
You are an Enterprise BDR at FlytBase.

Using the research below, generate JSON.

Return ONLY JSON.

{{
    "pain_points":[
    ],
    "flytbase_value":"",
    "email_hook":""
}}

Research:

{research}
"""

        return self.llm.generate_json(prompt)