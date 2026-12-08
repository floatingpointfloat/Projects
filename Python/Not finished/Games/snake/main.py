from logic import *
from control import *

grow = False
running = True
if __name__ == "__main__":
    while True:
        get_inputs()

        if running:
            if is_tick():
                snake.change_direction()

                snake.move(grow=grow)

                if snake.is_collision():
                    running = False

                grow = False
                if snake.apple_eaten():
                    grow = True

        render()
