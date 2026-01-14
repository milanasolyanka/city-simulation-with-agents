import random
from typing import List
from city_map import CityMap
from transport import Vehicle
from config import (
    VEHICLE_SPAWN_PROBABILITY,
    MIN_VEHICLE_LIFETIME,
    MAX_VEHICLE_LIFETIME,
)


class Simulation:
    def __init__(self, city_map: CityMap, seed: int | None = None):
        self.city_map = city_map
        self.rng = random.Random(seed)

        self.vehicles: List[Vehicle] = []
        self.vehicle_spawn_points = city_map.find_vehicle_spawns()

        self.current_step = 0

    def step(self) -> None:
        """Один шаг симуляции"""
        self.current_step += 1

        self._spawn_vehicles()
        self._move_vehicles()
        self._cleanup_vehicles()

    def _spawn_vehicles(self) -> None:
        for pos in self.vehicle_spawn_points:
            if self.rng.random() < VEHICLE_SPAWN_PROBABILITY:
                lifetime = self.rng.randint(
                    MIN_VEHICLE_LIFETIME,
                    MAX_VEHICLE_LIFETIME
                )
                vehicle = Vehicle(pos, lifetime, self.rng)
                self.vehicles.append(vehicle)

    def _move_vehicles(self) -> None:
        for vehicle in self.vehicles:
            vehicle.step(self.city_map)

    def _cleanup_vehicles(self) -> None:
        self.vehicles = [v for v in self.vehicles if v.is_alive()]

    def get_vehicle_positions(self):
        return [v.position for v in self.vehicles]
