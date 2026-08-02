# =========================================================
# Forge Construction Result Model
#
# Purpose:
# Represent a completed remediation
# construction produced by Forge.
#
# Philosophy:
# Construct.
# Do Not Execute.
#
# A ConstructionResult contains the
# remediation guidance produced from
# a trusted operational recommendation.
# =========================================================


class ConstructionResult:

    def __init__(
        self,
        status,
        priority,
        recommendation,
        construction_plan,
        notes
    ):

        self.status = status

        self.priority = priority

        self.recommendation = recommendation

        self.construction_plan = construction_plan

        self.notes = notes

    def __str__(self):

        plan = "\n".join(

            f"  {step}"

            for step in self.construction_plan

        )

        return (

            f"\nConstructionResult\n"

            f"------------------\n"

            f"Status: {self.status}\n"

            f"Priority: {self.priority}\n"

            f"Decision: {self.recommendation.decision}\n"

            f"Recommended Action: "
            f"{self.recommendation.recommended_action}\n"

            f"Confidence: "
            f"{self.recommendation.confidence}\n\n"

            f"Construction Plan:\n"

            f"{plan}\n\n"

            f"Notes:\n"

            f"{self.notes}"

        )