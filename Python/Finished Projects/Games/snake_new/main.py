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
                    stopped_running = True

                if snake.is_collision():
                    running = False
                    stopped_running = True

                grow = False
                if snake.apple_eaten():
                    grow = True
                    snake.score += 1
                    snake.new_apple()
                    snake.increase_speed()

            render_snake()

        else:
            if stopped_running:
                new_highscore, highscore = save_score(score=snake.score)
            render_game_over(new_highscore=new_highscore, highscore=highscore)
            stopped_running = False

            if get_inputs():
                running = True
