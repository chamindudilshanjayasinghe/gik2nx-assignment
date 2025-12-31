from mesa import Agent

class WorkerAgent(Agent):
    def __init__(self, unique_id, model):
        super().__init__(unique_id, model)
        self.current_task = None

    def step(self):
        # Logic handled in model
        pass
