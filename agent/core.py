class Agent:
    def __init__(self, name: str = "FinPilot"):
        self.name = name

    def run(self) -> str:
        return f"{self.name} Agent is running."
