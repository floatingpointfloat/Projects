import numpy as np
import random

game_width, game_height = 30, 30
center = [game_width // 2, game_height // 2]
matrix = np.zeros((game_width, game_height), dtype=np.int8)
directions = ["UP", "DOWN", "LEFT", "RIGHT"]
opposites = {"UP": "DOWN", "DOWN": "UP", "LEFT": "RIGHT", "RIGHT": "LEFT"}


class snake:
    def __init__(
        self,
        game_width=game_width,
        game_height=game_height,
        center=center,
        matrix=matrix,
    ):
        self.game_width = game_width
        self.game_height = game_height
        self.center = center
        self.head_pos = center.copy()
        self.matrix = matrix
        self.positions = [self.head_pos.copy()]
        self.time_per_tick = 0.2
        self.length = 1
        self.grow = False
        self.apple_pos = self.new_apple()
        self.direction = random.choice(directions)
        self.queued_direction = None
        self.score = 0

    def is_collision(self):
        positions = []
        for (
            pos
        ) in (
            self.positions
        ):  # makes it so the list can be converted into a set - that isn't possible with lists of lists
            positions.append(tuple(pos))

        if len(positions) != len(set(positions)):
            return True  # two identical positions mean a collision with the body of the snake

    def walls_collision(self):
        if (
            self.head_pos[0] < 0
            or self.head_pos[0] >= self.game_width
            or self.head_pos[1] < 0
            or self.head_pos[1] >= self.game_height
        ):
            return True

    def move(self, grow=False):
        direction = self.direction

        # if direction is None:
        #     raise RuntimeError("No direction has been given")

        # expected directions: UP, DOWN, LEFT, RIGHT
        if direction == "UP":
            self.head_pos[1] -= 1
        elif direction == "DOWN":
            self.head_pos[1] += 1
        elif direction == "LEFT":
            self.head_pos[0] -= 1
        elif direction == "RIGHT":
            self.head_pos[0] += 1

        if self.walls_collision():
            return False

        self.positions.insert(0, self.head_pos.copy())

        if not grow:
            self.matrix[self.head_pos[0]][self.head_pos[1]] = 1
            self.matrix[self.positions[-1][0]][self.positions[-1][1]] = 0
            self.positions.pop()
        elif grow:
            self.matrix[self.head_pos[0]][self.head_pos[1]] = 1

        return True

    def new_apple(self) -> list:
        while (
            True
        ):  # try to find positions until an empty slot on the board has been found
            if self.time_per_tick >= 0.08:
                new_pos = [
                    random.randint(0, self.game_width - 1),
                    random.randint(0, self.game_height - 1),
                ]
            else:
                new_pos = [
                    random.randint(1, self.game_width - 2),
                    random.randint(1, self.game_height - 2),
                ]

            if self.matrix[new_pos[0]][new_pos[1]] == 0:
                self.apple_pos = new_pos
                break
        return new_pos

    def apple_eaten(self):
        if self.apple_pos == self.head_pos:
            return True

    def request_direction_change(self, new_direction):
        if new_direction == opposites[self.direction]:
            return
        self.queued_direction = new_direction

    def change_direction(self):
        if self.queued_direction is not None:
            self.direction = self.queued_direction
            self.queued_direction = None

    def reset(self):
        self.matrix = np.zeros((game_width, game_height), dtype=np.int8)
        self.center = [game_width // 2, game_height // 2]
        self.head_pos = self.center.copy()
        self.positions = [self.head_pos.copy()]
        self.length = 1
        self.grow = False
        self.apple_pos = self.new_apple()
        self.direction = random.choice(directions)
        self.queued_direction = None
        self.time_per_tick = 0.2
        self.score = 0

    def increase_speed(self):
        self.time_per_tick = self.time_per_tick * 0.9
        print(f"Time per tick: {round(self.time_per_tick, 4)}s")
