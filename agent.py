import random
from multiprocessing import Process, Queue
from config import DIRECTIONS

STOP = (0, 0)

class AgentProcess(Process):
    """
    Агент-доставщик в отдельном процессе.
    Двигается случайно или эвристически по карте.
    """
    def __init__(self, agent_id: int, start_pos, obs_queue: Queue, action_queue: Queue, result_queue: Queue, seed=None):
        super().__init__()
        self.agent_id = agent_id
        self.position = start_pos
        self.obs_queue = obs_queue
        self.action_queue = action_queue
        self.result_queue = result_queue
        self.rng = random.Random(seed)
        self.steps = 0
        self.prev_move = None

    def run(self):
        while True:
            # получение наблюдения
            obs = self.obs_queue.get()
            if obs is None:
                break

            x, y, occupied, targets = obs
            possible_moves = []

            # формируем возможные направления
            for dx, dy in DIRECTIONS + [STOP]:
                nx, ny = x + dx, y + dy
                if (dx, dy) == STOP:
                    possible_moves.append((dx, dy))
                elif 0 <= nx < len(occupied) and 0 <= ny < len(occupied[0]):
                    if not occupied[nx][ny]:
                        possible_moves.append((dx, dy))

            # выбираем движение: 70% — продолжить предыдущее, иначе случайное
            if self.prev_move in possible_moves and self.prev_move != STOP and len(possible_moves) > 1 and self.rng.random() < 0.7:
                move = self.prev_move
            else:
                move = self.rng.choice(possible_moves)

            self.prev_move = move
            nx, ny = x + move[0], y + move[1]

            self.action_queue.put((self.agent_id, (nx, ny)))
            self.steps += 1

        # отправляем результат (количество шагов до цели)
        self.result_queue.put((self.agent_id, self.steps))
