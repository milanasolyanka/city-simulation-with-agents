from typing import List, Tuple


Cell = int
Position = Tuple[int, int]


class CityMap:
    def __init__(self, grid: List[List[Cell]]):
        self._grid = grid
        self.height = len(grid)
        self.width = len(grid[0])

    # ---------- базовые проверки ----------

    def is_inside(self, x: int, y: int) -> bool:
        return 0 <= x < self.height and 0 <= y < self.width

    def is_passable(self, x: int, y: int) -> bool:
        """
        Можно ли попасть в клетку:
        всё, кроме стен (1), считается проходимым
        """
        if not self.is_inside(x, y):
            return False
        return self._grid[x][y] != 1

    # ---------- поиск специальных клеток ----------

    def find_agent_starts(self) -> List[Position]:
        """Клетки со значением 2"""
        return self._find_cells_with_value(2)

    def find_vehicle_spawns(self) -> List[Position]:
        """Клетки со значением 3"""
        return self._find_cells_with_value(3)

    def find_targets(self) -> List[Position]:
        """Клетки со значением 4"""
        return self._find_cells_with_value(4)

    # ---------- служебный метод ----------

    def _find_cells_with_value(self, value: int) -> List[Position]:
        result: List[Position] = []

        for i in range(self.height):
            for j in range(self.width):
                if self._grid[i][j] == value:
                    result.append((i, j))

        return result

    # ---------- отладка ----------

    def print_summary(self) -> None:
        print("Размер карты:", self.height, "x", self.width)
        print("Старты агентов (2):", self.find_agent_starts())
        print("Спавны транспорта (3):", self.find_vehicle_spawns())
        print("Цели доставки (4):", self.find_targets())
