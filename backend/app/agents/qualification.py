class QualificationAgent:

    def qualify(self, lead):

        score = 0
        reasons = []

        company = lead.get("company", "")
        industry = lead.get("industry", "").lower()

        if company:
            score += 20
            reasons.append("Company identified")

        drone_industries = [
            "mining",
            "construction",
            "energy",
            "oil",
            "gas",
            "utilities",
            "manufacturing",
            "logistics",
            "warehouse",
            "telecom",
        ]

        if any(i in industry for i in drone_industries):
            score += 50
            reasons.append("Industry is a strong FlytBase fit")

        employees = lead.get("employees", 0)

        if employees >= 1000:
            score += 30
            reasons.append("Large enterprise")

        elif employees >= 200:
            score += 15
            reasons.append("Mid-sized company")

        if score >= 80:
            tier = "A"

        elif score >= 50:
            tier = "B"

        else:
            tier = "C"

        return {
            "score": score,
            "tier": tier,
            "reasons": reasons
        }