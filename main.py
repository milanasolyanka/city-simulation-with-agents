from map_loader import load_map_from_file
from city_map import CityMap


def main():
    grid = load_map_from_file("citymap.txt")
    city_map = CityMap(grid)

    city_map.print_summary()

    # пример проверки
    x, y = 5, 5
    print(f"Клетка ({x}, {y}) проходима:", city_map.is_passable(x, y))


if __name__ == "__main__":
    main()


