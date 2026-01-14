from typing import List


def load_map_from_file(path: str) -> List[List[int]]:
    """
    Загружает карту из текстового файла.
    Каждая строка — строка карты, каждый символ — число.
    """
    grid: List[List[int]] = []

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            row = [int(cell) for cell in line]
            grid.append(row)

    if not grid:
        raise ValueError("Файл карты пуст")

    width = len(grid[0])
    for row in grid:
        if len(row) != width:
            raise ValueError("Карта должна быть прямоугольной")

    return grid
