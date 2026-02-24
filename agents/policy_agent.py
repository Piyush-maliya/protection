import json

with open("policies/security_policy.json") as f:
    policy = json.load(f)


class PolicyAgent:

    def validate(self, plan):

        if plan["intent"] == "unknown":

            return False, "Unknown intent"

        target = plan["target"]

        if target in policy["blocked_files"]:

            return False, "Protected file blocked"

        for pattern in policy["blocked_patterns"]:

            if pattern in target:

                return False, "Sensitive pattern blocked"

        if not target.startswith(policy["allowed_root"]):

            return False, "Outside sandbox blocked"

        if plan["intent"] not in policy["allowed_actions"]:

            return False, "Action not allowed"

        return True, "Allowed"


policy_agent = PolicyAgent()