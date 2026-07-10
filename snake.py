import pygame, random
from pygame.locals import *


def on_grid_random():
    x = random.randint(0, 590)
    y = random.randint(0, 590)
    return(x // 10 * 10, y // 10 * 10)

def collision(c1, c2):
    return(c1[0] == c2[0]) and (c1[1] == c2[1])
pygame.init()
tela = pygame.display.set_mode((800, 600))
pygame.display.set_caption('Cobrinha')

up = 0
right = 1
down = 2
left = 3

snake = [(200, 200), (210,200), (220,200)]
snake_skin = pygame.Surface((10, 10))
snake_skin.fill((255, 255, 255)) 
my_direction = left

clock = pygame.time.Clock()

food_pos = on_grid_random()
food = pygame.Surface((10, 10))
food.fill((255, 0, 0))

while True:
    clock.tick(30)
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()

        if event.type == KEYDOWN:
            if event.key == K_UP:
                my_direction = up
        if event.type == KEYDOWN:
            if event.key == K_DOWN:
                my_direction = down
        if event.type == KEYDOWN:
            if event.key == K_RIGHT:
                my_direction = right
        if event.type == KEYDOWN:
            if event.key == K_LEFT:
                my_direction = left

    if collision (snake[0], food_pos):
        food_pos = on_grid_random()
        snake.append((0, 0))

    for i in range(len(snake) - 1, 0, - 1):
        snake[i] = (snake[i-1][0], snake[i-1][1])
        
    if my_direction == up:
        snake[0] = (snake[0][0], snake[0][1] - 10)
    if my_direction == down:
        snake[0] = (snake[0][0], snake[0][1] + 10)
    if my_direction == right:
        snake[0] = (snake[0][0] + 10, snake[0][1])
    if my_direction == left:
        snake[0] = (snake[0][0] - 10, snake[0][1])



    tela.fill((0, 0, 0))
    tela.blit(food, food_pos)
    for pos in snake:
        tela.blit(snake_skin, pos)
    pygame.display.update()