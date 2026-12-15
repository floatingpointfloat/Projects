import pygame
from logic import snake, game_height, game_width
from sys import exit
import time

WIDTH, HEIGHT = 700, 700
while True:
    if WIDTH % game_width != 0:
        WIDTH -= 1
        HEIGHT -= 1
    else:
        break

PIXELS_PER_TILE = WIDTH / game_width

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("snake")
clock = pygame.time.Clock()

score_font = pygame.font.SysFont(None, 32)
game_over_font = pygame.font.SysFont(None, 72)


snake = snake()

colors = ["#A6E3A1", "#40A02B", "#F38BA8"]

global start_time
start_time = time.time()


def get_inputs_running():
    global start_time
    keys = pygame.key.get_pressed()
    for key in keys:
        pass

    for event in pygame.event.get():
        if event.type == pygame.QUIT or (
            event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
        ):
            pygame.quit()
            exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP or event.key == pygame.K_w:
                snake.request_direction_change(new_direction="UP")
            if event.key == pygame.K_DOWN or event.key == pygame.K_s:
                snake.request_direction_change(new_direction="DOWN")
            if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                snake.request_direction_change(new_direction="LEFT")
            if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                snake.request_direction_change(new_direction="RIGHT")
            if event.key == pygame.K_SPACE or event.key == pygame.K_r:
                snake.reset()
                start_time = time.time()


def get_inputs():
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (
            event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
        ):
            pygame.quit()
            exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE or event.key == pygame.K_r:
                snake.reset()
                return True


def render_snake(running=True, flip=True):
    global score_font
    screen.fill((0, 0, 0))  # reset the screen to a black color

    # drawing the snake
    for idx, pos in reversed(list(enumerate(snake.positions))):
        if idx == 0:
            pygame.draw.rect(
                screen,
                colors[1],
                (
                    pos[0] * PIXELS_PER_TILE,
                    pos[1] * PIXELS_PER_TILE,
                    PIXELS_PER_TILE,
                    PIXELS_PER_TILE,
                ),
                border_radius=3,
            )
        else:
            pygame.draw.rect(
                screen,
                colors[0],
                (
                    pos[0] * PIXELS_PER_TILE,
                    pos[1] * PIXELS_PER_TILE,
                    PIXELS_PER_TILE,
                    PIXELS_PER_TILE,
                ),
                border_radius=3,
            )

    # drawing the apple
    pygame.draw.rect(
        screen,
        colors[2],
        (
            snake.apple_pos[0] * PIXELS_PER_TILE,
            snake.apple_pos[1] * PIXELS_PER_TILE,
            PIXELS_PER_TILE,
            PIXELS_PER_TILE,
        ),
    )

    # draw the score
    if running:
        text_surface = score_font.render(f"Score: {snake.score}", True, (255, 255, 255))
        screen.blit(text_surface, (10, 10))

    if flip:
        pygame.display.set_caption(
            f"snake | time per tick: {round(snake.time_per_tick, 3)}s"
        )
        pygame.display.flip()
        clock.tick(120)


def render_game_over(highscore=0, new_highscore=False):
    render_snake(running=False, flip=False)

    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 150))
    screen.blit(overlay, (0, 0))

    title = game_over_font.render("Game Over", True, colors[2])
    if not new_highscore:
        score_text = score_font.render(
            f"Score: {snake.score} | Highscore: {highscore}", True, (205, 214, 244)
        )
    else:
        score_text = score_font.render(
            f"New Highscore! | Score: {snake.score}", True, (205, 214, 244)
        )
    hint_text = score_font.render("SPACE or R für restart", True, (205, 214, 244))

    screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 45)))
    screen.blit(score_text, score_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 10)))
    screen.blit(hint_text, hint_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50)))

    pygame.display.flip()
    clock.tick(60)


def is_tick():
    global start_time
    now = time.time()
    if now - start_time >= snake.time_per_tick:
        start_time = now
        return True
    return False
