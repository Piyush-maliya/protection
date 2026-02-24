import datetime

class MemoryAgent:

    def __init__(self):
        self.log_file = "logs/system.log"

    def log(self, agent, message):

        timestamp = datetime.datetime.now()

        entry = f"[{timestamp}] [{agent}] {message}"

        print(entry)

        with open(self.log_file, "a") as f:
            f.write(entry + "\n")


memory_agent = MemoryAgent()