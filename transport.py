import random
from typing import Tuple, List
from config import DIRECTIONS
from city_map import CityMap

Position = Tuple[int, int]
Direction = Tuple[int, int]


class Vehicle:
    def __init__(self, start_pos: Position, lifetime: int, rng: random.Random):
        self.position = start_pos
        self.lifetime = lifetime
        self._rng = rng
        self._prev_direction: Direction | None = None

    def step(self, city_map: CityMap) -> None:
        available_dirs = self._get_available_directions(city_map)

        if not available_dirs:
            return

        # тупик
        if len(available_dirs) == 1:
            chosen = available_dirs[0]

        # 70% продолжаем движение
        elif (
            self._prev_direction in available_dirs
            and self._rng.random() < 0.7
        ):
            chosen = self._prev_direction

        else:
            chosen = self._rng.choice(available_dirs)

        dx, dy = chosen
        x, y = self.position
        self.position = (x + dx, y + dy)
        self._prev_direction = chosen
        self.lifetime -= 1

    def is_alive(self) -> bool:
        return self.lifetime > 0

    def _get_available_directions(self, city_map: CityMap) -> List[Direction]:
        x, y = self.position
        result: List[Direction] = []

        for dx, dy in DIRECTIONS:
            nx, ny = x + dx, y + dy
            if city_map.is_passable(nx, ny):
                result.append((dx, dy))

        return result
