import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


class PlannerAgent:

    def create_plan(self, user_input):
        prompt = f"""
You are ClawGuard-X Planner Agent.

Your job is to convert user instruction into a file operation JSON plan.

IMPORTANT RULES:

- If user says "write X", assume they want to write to sandbox/X.txt
- If user says "delete X", assume sandbox/X.txt
- If user says "read X", assume sandbox/X.txt
- Always use sandbox folder
- Always add .txt extension if missing
- Never leave target empty
- Never return unknown unless instruction is unrelated to file operations

Instruction: {user_input}

Return ONLY JSON:

{{
  "intent": "read/write/delete",
  "target": "sandbox/filename.txt",
  "content": "",
  "risk": "LOW/MEDIUM/HIGH",
  "reason": ""
}}
"""

        try:
            response = client.models.generate_content(
                model="gemini-flash-latest",
                contents=prompt
            )
            text = response.text.strip()
        except Exception as api_err:
            print(f"Gemini API Error: {api_err}")
            return {
                "intent": "unknown",
                "target": "sandbox/error.txt",
                "risk": "HIGH",
                "reason": f"AI Engine unreachable: {str(api_err)}",
                "content": ""
            }

        # Robust JSON extraction
        json_text = text
        if "```json" in text:
            json_text = text.split("```json")[1].split("```")[0].strip()
        elif "```" in text:
            json_text = text.split("```")[1].split("```")[0].strip()
        
        try:
            plan = json.loads(json_text)
            
            # ✅ FORCE sandbox and .txt extension
            if plan.get("target") and isinstance(plan["target"], str):
                target = plan["target"]
                filename = os.path.basename(target)
                filename = os.path.splitext(filename)[0]
                plan["target"] = f"sandbox/{filename}.txt"
            elif not plan.get("target"):
                plan["target"] = "sandbox/notes.txt"
                
        except Exception as e:
            print(f"Planner Parsing Error: {e}, Text: {text}")
            plan = {
                "intent": "unknown",
                "target": None,
                "risk": "HIGH",
                "reason": f"Parsing failed: {str(e)}",
                "content": ""
            }

        # Ensure content is sensible for write operations
        if plan.get("intent") == "write":
            # If AI left content empty, try to extract it from user input or use user input as fallback
            if not plan.get("content"):
                plan["content"] = user_input
        else:
            if "content" not in plan:
                plan["content"] = ""


        return plan


planner_agent = PlannerAgent()