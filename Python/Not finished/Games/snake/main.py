from logic import *
from control import *

grow = False
if __name__ == "__main__":
    while True:
        get_inputs()

        if is_tick():
            snake.move(grow=grow)

            grow = False
            if snake.apple_eaten():
                grow = True

        render()
