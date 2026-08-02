# =========================================================
# Forge Recommendation Model
#
# Purpose:
# Represent a standardized operational
# recommendation received by Forge.
#
# Philosophy:
# Construct.
# Do Not Execute.
#
# Forge receives trusted operational
# decisions and constructs a practical
# remediation plan for human review.
# =========================================================


class Recommendation:

    def __init__(
        self,
        decision,
        priority,
        recommended_action,
        reason,
        confidence
    ):

        self.decision = decision

        self.priority = priority

        self.recommended_action = recommended_action

        self.reason = reason

        self.confidence = confidence

    def __str__(self):

        return (
            f"Recommendation("
            f"decision='{self.decision}', "
            f"priority='{self.priority}', "
            f"recommended_action='{self.recommended_action}', "
            f"reason='{self.reason}', "
            f"confidence={self.confidence}"
            f")"
        )