# main.py

import time
from map_loader import load_map_from_file
from city_map import CityMap
from simulation import Simulation


def main():
    grid = load_map_from_file("citymap.txt")
    city_map = CityMap(grid)

    sim = Simulation(city_map, seed=42)

    print("=== Запуск симуляции (этап 3) ===")

    for _ in range(50):
        sim.step()
        print(
            f"Шаг {sim.current_step:03d} | "
            f"Транспортных средств: {len(sim.vehicles)} | "
            f"Позиции: {sim.get_vehicle_positions()}"
        )
        time.sleep(0.1)

    print("=== Симуляция завершена ===")


if __name__ == "__main__":
    main()
