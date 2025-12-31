from mesa import Model
from mesa.time import RandomActivation
from mesa.space import MultiGrid
from agents import WorkerAgent
import random

class Task:
    def __init__(self, task_id, required_agents, duration):
        self.task_id = task_id
        self.required_agents = required_agents
        self.remaining = duration
        self.assigned_agents = []

class CoopSchedulingModel(Model):
    def __init__(self, width=5, height=5):
        super().__init__()

        self.grid = MultiGrid(width, height, torus=False)
        self.schedule = RandomActivation(self)

        # ---- Create 3 worker agents ----
        self.workers = []
        for i in range(3):
            agent = WorkerAgent(i, self)
            self.schedule.add(agent)
            self.workers.append(agent)
            self.grid.place_agent(agent, (i + 1, 2))

        # ---- Create 50 tasks ----
        self.tasks = []
        for i in range(50):
            required_agents = random.choice([1, 2, 3])
            duration = random.randint(2, 5)
            self.tasks.append(Task(i, required_agents, duration))

        self.current_step = 0

    def step(self):
        self.current_step += 1

        # ---- Log step ----
        print(f'{{"type":"get_step","step":{self.current_step}}}')

        # ---- Update running tasks ----
        for task in self.tasks:
            if task.assigned_agents:
                task.remaining -= 1
                if task.remaining <= 0:
                    for agent in task.assigned_agents:
                        agent.current_task = None
                    task.assigned_agents = []

        # ---- Assign new tasks ----
        for task in self.tasks:
            if not task.assigned_agents:
                free_agents = [a for a in self.workers if a.current_task is None]
                if len(free_agents) >= task.required_agents:
                    assigned = free_agents[:task.required_agents]
                    task.assigned_agents = assigned
                    for agent in assigned:
                        agent.current_task = task

        # ---- Print agent states ----
        for agent in self.workers:
            if agent.current_task:
                print(f"Agent {agent.unique_id}: Task {agent.current_task.task_id}")
            else:
                print(f"Agent {agent.unique_id}: Idle")

        self.schedule.step()
