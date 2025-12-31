from mesa.visualization.ModularVisualization import ModularServer
from mesa.visualization.modules import CanvasGrid
from model import CoopSchedulingModel
from agents import WorkerAgent

def portrayal(agent):
    if isinstance(agent, WorkerAgent):
        if agent.current_task is None:
            color = "gray"
        else:
            colors = ["red", "blue", "green", "orange", "purple"]
            color = colors[agent.current_task.task_id % len(colors)]

        return {
            "Shape": "circle",
            "Filled": "true",
            "Layer": 1,
            "Color": color,
            "r": 0.6,
        }

grid = CanvasGrid(portrayal, 5, 5, 500, 500)

server = ModularServer(
    CoopSchedulingModel,
    [grid],
    "Task 2 – Cooperative Scheduling (VG)",
    {}
)

server.port = 8522
server.launch()
