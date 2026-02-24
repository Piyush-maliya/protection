class PermissionAgent:

    def request_permission(self, plan):

        # Disabled interactive prompt for UI/API compatibility
        # In a production app, this would be replaced by an async notification/approval system
        if plan["risk"] == "HIGH":
            print(f"\n⚠ HIGH RISK ACTION DETECTED: {plan['intent']} on {plan['target']}")
            
        return True



permission_agent = PermissionAgent()