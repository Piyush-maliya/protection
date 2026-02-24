from agents.planner_agent import planner_agent
from agents.policy_agent import policy_agent
from agents.permission_agent import permission_agent
from agents.executor_agent import executor_agent
from agents.memory_agent import memory_agent
from agents.voice_agent import voice_agent


class EnforcementEngine:

    # Existing method (unchanged)
    def handle(self, user_input):

        # Planner Agent
        plan = planner_agent.create_plan(user_input)
        memory_agent.log("PLANNER", f"Plan created: {plan}")

        return self._execute_plan(plan)


    # ✅ NEW METHOD (fix for your current error)
    def handle_plan(self, plan):

        memory_agent.log("PLANNER", f"Plan received: {plan}")

        return self._execute_plan(plan)


    # ✅ Common execution pipeline (professional design)
    def _execute_plan(self, plan):

        # Policy Agent
        allowed, reason = policy_agent.validate(plan)
        memory_agent.log("POLICY", reason)

        if not allowed:

            memory_agent.log("SYSTEM", "ACTION BLOCKED")
            return "Blocked"

        # Permission Agent
        permitted = permission_agent.request_permission(plan)

        if not permitted:

            memory_agent.log("PERMISSION", "User denied action")
            return "Denied"

        # Executor Agent
        result = executor_agent.execute(plan)
        memory_agent.log("EXECUTOR", result)

        return result


engine = EnforcementEngine()