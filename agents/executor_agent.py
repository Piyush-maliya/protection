import os


class ExecutorAgent:

    def execute(self, plan):

        intent = plan.get("intent")
        target = plan.get("target")
        content = plan.get("content", "")

        if intent == "write":

            # Create folder if needed
            folder = os.path.dirname(target)

            if folder and not os.path.exists(folder):
                os.makedirs(folder, exist_ok=True)

            # Write to file
            with open(target, "w", encoding="utf-8") as f:
                f.write(content)

            return f"File written successfully: {target}"


        elif intent == "read":

            if not os.path.exists(target):
                return "File does not exist"

            with open(target, "r", encoding="utf-8") as f:
                return f.read()


        elif intent == "delete":

            actual_target = None

    # Check exact filename
            if os.path.exists(target):
                actual_target = target

    # Check with .txt extension
            elif os.path.exists(target + ".txt"):
                actual_target = target + ".txt"

            else:
                return f"File does not exist: {target}"

            # Remove interactive confirmation for delete
            os.remove(actual_target)

            return f"File deleted: {actual_target}"



        return "Unknown intent"


executor_agent = ExecutorAgent()