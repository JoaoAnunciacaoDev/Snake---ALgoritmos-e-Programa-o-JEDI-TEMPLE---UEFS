import pygame, random, sys
from pygame.locals import *


def on_grid_random():
    x = random.randint(0, 790)
    y = random.randint(0, 590)
    return (x // 10 * 10, y // 10 * 10)

def collision(c1, c2):
    return (c1[0] == c2[0]) and (c1[1] == c2[1])

pygame.init()
tela = pygame.display.set_mode((800, 600))
pygame.display.set_caption('Cobrinha')

# Fontes
font_score = pygame.font.SysFont('arial', 20, True)
font_game_over = pygame.font.SysFont('arial', 50, True)
font_msg = pygame.font.SysFont('arial', 20, True)

up = 0
right = 1
down = 2
left = 3

snake = [(200, 200), (210, 200), (220, 200)]
snake_skin = pygame.Surface((10, 10))
snake_skin.fill((255, 255, 255)) 
my_direction = left

clock = pygame.time.Clock()

food_pos = on_grid_random()
food = pygame.Surface((10, 10))
food.fill((255, 0, 0))

game_over = False

while True:
    clock.tick(30)
    
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

        if event.type == KEYDOWN:
            if game_over:
                if event.key == K_SPACE:
                    # Reinicia o jogo para o estado inicial
                    snake = [(200, 200), (210, 200), (220, 200)]
                    my_direction = left
                    food_pos = on_grid_random()
                    game_over = False
                elif event.key == K_ESCAPE:
                    pygame.quit()
                    sys.exit()
            else:
                if event.key == K_UP and my_direction != down:
                    my_direction = up
                elif event.key == K_DOWN and my_direction != up:
                    my_direction = down
                elif event.key == K_RIGHT and my_direction != left:
                    my_direction = right
                elif event.key == K_LEFT and my_direction != right:
                    my_direction = left
                elif event.key == K_ESCAPE:
                    pygame.quit()
                    sys.exit()

    if not game_over:
        # Move o corpo da cobrinha (cada segmento segue o anterior)
        for i in range(len(snake) - 1, 0, -1):
            snake[i] = (snake[i-1][0], snake[i-1][1])
            
        # Move a cabeça
        if my_direction == up:
            snake[0] = (snake[0][0], snake[0][1] - 10)
        elif my_direction == down:
            snake[0] = (snake[0][0], snake[0][1] + 10)
        elif my_direction == right:
            snake[0] = (snake[0][0] + 10, snake[0][1])
        elif my_direction == left:
            snake[0] = (snake[0][0] - 10, snake[0][1])

        # Travessia de borda estilo Pac-Man
        x, y = snake[0]
        if x >= 800:
            x = 0
        elif x < 0:
            x = 790
        if y >= 600:
            y = 0
        elif y < 0:
            y = 590
        snake[0] = (x, y)

        # Verifica colisão com a comida
        if collision(snake[0], food_pos):
            food_pos = on_grid_random()
            snake.append((0, 0))

        # Verifica colisão com o próprio corpo
        for segment in snake[1:]:
            if collision(snake[0], segment):
                game_over = True
                break

    # Renderização da tela
    tela.fill((0, 0, 0))
    
    if game_over:
        text_game_over = font_game_over.render('FIM DE JOGO', True, (255, 0, 0))
        text_score = font_msg.render(f'Pontuação Final: {len(snake) - 3}', True, (255, 255, 255))
        text_restart = font_msg.render('Pressione ESPAÇO para jogar novamente ou ESC para sair', True, (255, 255, 255))
        
        # Centraliza o texto na tela
        tela.blit(text_game_over, (800 // 2 - text_game_over.get_width() // 2, 200))
        tela.blit(text_score, (800 // 2 - text_score.get_width() // 2, 280))
        tela.blit(text_restart, (800 // 2 - text_restart.get_width() // 2, 350))
    else:
        # Desenha a comida e a cobrinha
        tela.blit(food, food_pos)
        for pos in snake:
            tela.blit(snake_skin, pos)
            
        # Renderiza a pontuação
        score_text = font_score.render(f'Pontos: {len(snake) - 3}', True, (255, 255, 255))
        tela.blit(score_text, (10, 10))
        
    pygame.display.update()