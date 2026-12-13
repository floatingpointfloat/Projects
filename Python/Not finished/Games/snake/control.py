import pygame
from logic import snake, game_height, game_width
from sys import exit
import time

WIDTH, HEIGHT = 700, 700
PIXELS_PER_TILE = WIDTH // game_width

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("snake")
clock = pygame.time.Clock()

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


def render_snake():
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

    pygame.display.flip()

    clock.tick(60)


def render_game_over():
    render_snake()


def is_tick():
    global start_time
    now = time.time()
    if now - start_time >= snake.time_per_tick:
        start_time = now
        return True
    return False
