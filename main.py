# =========================================================
# Forge Demonstration
#
# Purpose:
# Demonstrate the complete Forge workflow.
#
# Philosophy:
# Receive a trusted recommendation.
# Construct a remediation plan.
# =========================================================

from engine.forge_engine import ForgeEngine

from models.recommendation import Recommendation


def main():

    recommendation = Recommendation(

        decision="CORRECTABLE",

        priority="HIGH",

        recommended_action="VERIFY_CONFIGURATION",

        reason="Configuration drift detected.",

        confidence=0.94

    )

    forge = ForgeEngine()

    result = forge.construct(
        recommendation
    )

    print(result)


if __name__ == "__main__":

    main()