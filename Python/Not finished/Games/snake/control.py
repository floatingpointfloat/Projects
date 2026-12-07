import pygame
from logic import snake, game_height, game_width
from sys import exit

WIDTH, HEIGHT = 500, 500
PIXELS_PER_TILE = WIDTH // game_width

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("snake")
clock = pygame.time.Clock()

snake = snake()

colors = []

def get_inputs():
    keys = pygame.key.get_pressed()
    for key in keys:
        pass
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            pygame.quit()
            exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP or event.key == pygame.K_w:
                pass
            if event.key == pygame.K_DOWN or event.key == pygame.K_s:
                pass
            if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                pass
            if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                pass
            
def render():
    screen.fill((0, 0, 0)) # reset the screen to a black color
    
    # for x in game_width:
    #     for y in game_height:
    #         pygame.draw.rect(screen, )