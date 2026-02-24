import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from core.enforcement_engine import engine
from agents.planner_agent import planner_agent

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request model
class CommandRequest(BaseModel):
    command: str
    content: str | None = None

@app.post("/execute")
def execute(req: CommandRequest):
    try:
        plan = planner_agent.create_plan(req.command)
        
        if plan.get("intent") == "write" and req.content:
            plan["content"] = req.content
            
        result = engine.handle_plan(plan)
        return {
            "status": "processed",
            "plan": plan,
            "result": result
        }
    except Exception as e:
        print(f"Execution Error: {e}")
        return {
            "status": "error",
            "message": str(e)
        }


@app.get("/logs")
async def get_logs():
    log_file = "logs/system.log"
    if not os.path.exists(log_file):
        return {"logs": []}
    with open(log_file, "r") as f:
        # Return last 50 lines
        lines = f.readlines()
        return {"logs": [line.strip() for line in lines[-50:]]}

@app.get("/files")
async def list_files():
    sandbox_path = "sandbox"
    if not os.path.exists(sandbox_path):
        return {"files": []}
    return {"files": os.listdir(sandbox_path)}

@app.get("/files/{filename}")
async def read_file(filename: str):
    file_path = os.path.join("sandbox", filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    with open(file_path, "r") as f:
        return {"content": f.read()}

# Serve Static Files (Last to avoid intercepting other routes)
app.mount("/", StaticFiles(directory="ui", html=True), name="ui")
