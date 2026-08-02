# =========================================================
# Forge Engine
#
# Purpose:
# Coordinate remediation construction.
#
# Philosophy:
# Construct.
# Do Not Execute.
#
# The Forge Engine receives a trusted
# Recommendation and delegates the work
# to the appropriate constructor.
# =========================================================

from constructors.configuration_constructor import (
    ConfigurationConstructor
)

from models.recommendation import Recommendation


class ForgeEngine:

    def construct(
        self,
        recommendation: Recommendation
    ):

        if (
            recommendation.recommended_action
            == "VERIFY_CONFIGURATION"
        ):

            constructor = (
                ConfigurationConstructor()
            )

            return constructor.construct(
                recommendation
            )

        raise ValueError(

            f"No constructor exists for "
            f"recommended action: "
            f"{recommendation.recommended_action}"

        )