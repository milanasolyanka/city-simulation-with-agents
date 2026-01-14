# main.py
import time
from map_loader import load_map_from_file
from city_map import CityMap
from simulation import Simulation

def main():
    # загрузка карты
    grid = load_map_from_file("citymap.txt")
    city_map = CityMap(grid)

    sim = Simulation(city_map, seed=42)

    # задаём стартовые позиции агентов (на базе маркеров 2)
    agent_starts = city_map.find_agent_starts()  # список кортежей (x,y)
    sim.start_agents(agent_starts)

    # симуляция 50 шагов
    for step in range(50):
        # занятые клетки для агентов
        occupied = [[False]*city_map.width for _ in range(city_map.height)]
        for pos in sim.agent_positions.values():
            x, y = pos
            occupied[x][y] = True
        for pos in sim.get_vehicle_positions():
            x, y = pos
            occupied[x][y] = True

        # отправляем наблюдения агентам
        for i in range(len(agent_starts)):
            x, y = sim.agent_positions[i]
            sim.obs_queues[i].put((x, y, occupied, city_map.find_targets()))

        # шаг транспорта
        sim.step()

        # получаем действия агентов и обновляем позиции
        for _ in range(len(agent_starts)):
            agent_id, (nx, ny) = sim.action_queue.get()
            sim.agent_positions[agent_id] = (nx, ny)

        print(f"Step {step+1}:")
        for i, pos in sim.agent_positions.items():
            print(f"  Agent {i}: {pos}")

        time.sleep(0.1)

    # завершаем процессы агентов
    sim.stop_agents()
    print("Симуляция завершена")

if __name__ == "__main__":
    main()
