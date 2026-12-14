from logic import *
from control import *
from save_score import *

grow = False
running = True
if __name__ == "__main__":
    while True:

        if running:
            get_inputs_running()

            if is_tick():
                snake.change_direction()

                if not snake.move(grow=grow):
                    running = False

                if snake.is_collision():
                    running = False

                grow = False
                if snake.apple_eaten():
                    grow = True
                    snake.score += 1
                    snake.new_apple()
                    snake.increase_speed()

            render_snake()

        else:
            new_highscore, highscore = save_score(score=snake.score)
            render_game_over(new_highscore=new_highscore, highscore=highscore)

            if get_inputs():
                running = True
