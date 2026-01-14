import random
from typing import List
from city_map import CityMap
from transport import Vehicle
from config import (
    VEHICLE_SPAWN_PROBABILITY,
    MIN_VEHICLE_LIFETIME,
    MAX_VEHICLE_LIFETIME,
)
from agent import AgentProcess
from multiprocessing import Manager, Queue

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
    
    
    """
    АГЕНТЫ
    """

    def start_agents(self, agent_starts):
        """
        Запуск агентов как отдельных процессов.
        """
        manager = Manager()
        self.agent_positions = manager.dict({i: agent_starts[i] for i in range(len(agent_starts))})
        self.alive_agents = manager.dict({i: True for i in range(len(agent_starts))})
        self.action_queue = manager.Queue()
        self.obs_queues = {i: manager.Queue() for i in range(len(agent_starts))}
        self.result_queue = manager.Queue()

        self.agents = []
        for i in range(len(agent_starts)):
            agent_proc = AgentProcess(
                agent_id=i,
                start_pos=agent_starts[i],
                obs_queue=self.obs_queues[i],
                action_queue=self.action_queue,
                result_queue=self.result_queue
            )
            agent_proc.start()
            self.agents.append(agent_proc)

    def stop_agents(self):
        # сигнализация о завершении
        for q in self.obs_queues.values():
            q.put(None)
        for agent in self.agents:
            agent.join()
