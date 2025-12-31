from mesa.visualization.ModularVisualization import ModularServer
from mesa.visualization.modules import CanvasGrid, ChartModule
from model import ParkingLotModel
from agents import CarAgent, ParkingSpaceAgent

def portrayal(agent):
    if isinstance(agent, ParkingSpaceAgent):
        return {
            "Shape": "rect", "w": 1, "h": 1,
            "Filled": "true",
            "Layer": 0,
            "Color": "gray" if agent.is_free else "red",
        }
    if isinstance(agent, CarAgent):
        return {
            "Shape": "circle", "r": 0.5,
            "Filled": "true",
            "Layer": 1,
            "Color": "blue" if not agent.parked else "green",
        }

grid = CanvasGrid(portrayal, 15, 15, 500, 500)
chart = ChartModule([{"Label": "parked_cars"}], data_collector_name="datacollector")

server = ModularServer(
    ParkingLotModel,
    [grid, chart],
    "Task 1: Parking Lot",
    {"width": 15, "height": 15, "num_cars": 10, "num_spaces": 5},
)
server.port = 8521
server.launch()
