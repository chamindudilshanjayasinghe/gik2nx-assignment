from mesa import Agent
import random

class ParkingSpaceAgent(Agent):
    def __init__(self, model, unique_id):
        super().__init__(unique_id, model)
        self.occupied_by = None

    @property
    def is_free(self):
        return self.occupied_by is None


class CarAgent(Agent):
    def __init__(self, model, unique_id):
        super().__init__(unique_id, model)
        self.parked = False
        self.park_timer = 0
        self.leave_after = random.randint(3, 5)
        self.steps_until_first_park = None
        self._steps_counter = 0

    def step(self):
        self._steps_counter += 1

        if self.parked:
            self.park_timer += 1
            if self.park_timer >= self.leave_after:
                self._leave_parking()
            return

        target = self.model.find_nearest_free_space(self.pos)
        if target is None:
            self._random_move()
            return

        self._move_towards(target)

        if self.pos == target.pos and target.is_free:
            target.occupied_by = self.unique_id
            self.parked = True
            self.park_timer = 0
            self.leave_after = random.randint(3, 5)

            if self.steps_until_first_park is None:
                self.steps_until_first_park = self._steps_counter

    def _leave_parking(self):
        cell_agents = self.model.grid.get_cell_list_contents([self.pos])
        for a in cell_agents:
            if isinstance(a, ParkingSpaceAgent) and a.occupied_by == self.unique_id:
                a.occupied_by = None

        self.parked = False
        self.park_timer = 0

    def _random_move(self):
        neighbors = self.model.grid.get_neighborhood(
            self.pos, moore=True, include_center=False
        )
        new_pos = self.random.choice(neighbors)
        self.model.grid.move_agent(self, new_pos)

    def _move_towards(self, target):
        x, y = self.pos
        tx, ty = target.pos

        dx = 0 if tx == x else (1 if tx > x else -1)
        dy = 0 if ty == y else (1 if ty > y else -1)

        new_pos = (x + dx, y + dy)
        if self.model.grid.out_of_bounds(new_pos):
            self._random_move()
        else:
            self.model.grid.move_agent(self, new_pos)
