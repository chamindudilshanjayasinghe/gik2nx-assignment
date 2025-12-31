from mesa import Model
from mesa.time import RandomActivation
from mesa.space import MultiGrid
from mesa.datacollection import DataCollector
from agents import CarAgent, ParkingSpaceAgent

def count_parked(model):
    return sum(1 for c in model.cars if c.parked)

def avg_steps_to_first_park(model):
    vals = [c.steps_until_first_park for c in model.cars if c.steps_until_first_park is not None]
    return (sum(vals) / len(vals)) if vals else 0

class ParkingLotModel(Model):
    def __init__(self, width=15, height=15, num_cars=10, num_spaces=5):
        super().__init__()
        self.grid = MultiGrid(width, height, torus=False)
        self.schedule = RandomActivation(self)

        self.cars = []
        self.spaces = []

        # parking spaces
        for i in range(num_spaces):
            p = ParkingSpaceAgent(self, unique_id=f"p{i}")
            self.schedule.add(p)
            self.spaces.append(p)
            self.grid.place_agent(p, (self.random.randrange(width), self.random.randrange(height)))

        # cars
        for i in range(num_cars):
            c = CarAgent(self, unique_id=f"c{i}")
            self.schedule.add(c)
            self.cars.append(c)
            self.grid.place_agent(c, (self.random.randrange(width), self.random.randrange(height)))

        self.datacollector = DataCollector(
            model_reporters={
                "parked_cars": count_parked,
                "avg_steps_to_first_park": avg_steps_to_first_park,
            }
        )

    def find_nearest_free_space(self, pos):
        free_spaces = [p for p in self.spaces if p.is_free]
        if not free_spaces:
            return None
        x, y = pos
        return min(free_spaces, key=lambda p: abs(p.pos[0]-x) + abs(p.pos[1]-y))

    def step(self):
        self.datacollector.collect(self)
        self.schedule.step()
