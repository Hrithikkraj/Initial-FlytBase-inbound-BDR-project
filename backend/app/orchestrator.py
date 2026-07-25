from app.agents.lead_parser import LeadParserAgent
from app.agents.qualification import QualificationAgent
from app.agents.research import ResearchAgent
from app.agents.personalization import PersonalizationAgent
from app.agents.email import EmailAgent


class Orchestrator:

    def __init__(self):
        self.parser = LeadParserAgent()
        self.qualifier = QualificationAgent()
        self.research = ResearchAgent()
        self.personalization = PersonalizationAgent()
        self.email = EmailAgent()

    def run(self, raw_email):

        try:
            lead = self.parser.parse(raw_email)

            qualification = self.qualifier.qualify(lead)

            research = self.research.run(lead)

            personalization = self.personalization.personalize(research)

            email = self.email.generate_email(
                lead,
                research,
                personalization,
            )

            return {
                "success": True,
                "lead": lead,
                "qualification": qualification,
                "research": research,
                "personalization": personalization,
                "email": email,
            }

        except Exception as e:

            return {
                "success": False,
                "error": str(e),
            }