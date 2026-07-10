import pygame # importa o pygame
from random import randint
from pygame.locals import * # importa todas as funções e constantes que o submódulo locals contém
from sys import exit # importa a função de fechar a janela

pygame.init()

#música_de_fundo = pygame.mixer.music.load('Saria.mp3')
#pygame.mixer.music.play(-1)

largura = 1280
altura = 720

x = largura / 2 # variavéis para mover o objeto na tela
y = altura / 2

x_vermelho = randint(100, 1180) # valores aleatórios para gerar o objeto
y_vermelho = randint(100, 620)

fonte = pygame.font.SysFont('arial', 40, True, False) # função para inclusão de texto, primeiro parâmetro nome da fonte, depois tamanho, se está em negrito, depois em itálico
tela = pygame.display.set_mode((largura, altura)) # váriavel para controlar o tamanho da janela
pygame.display.set_caption('Joguinho') # Muda o nome da janela
clock = pygame.time.Clock() 

pontos = 0 # contadora de pontos

while True: # loop principal do jogo
    clock.tick(60) # usar para controlar os frames do jogo
    tela.fill((0, 0, 0)) # preencher tela na cor preta
    mensagem = f'Pontos: {pontos}' # texto contendo os pontos
    texto_formatado = fonte.render(mensagem, True, (255, 255, 255)) # formata o texto da mensagem, PAR 1 conteúdo, PAR 2 antiserrilhamento, PAR 3 cor

    for event in pygame.event.get(): # loop for para identificar quando um evento acontecer, por exemplo quando for pressionado uma tecla
        if event.type == QUIT:
            pygame.quit()
            exit()
        '''
            if event.type == KEYDOWN: # se alguma tecla foi apertada
            if event.key == K_a:
                x -= 20 
            if event.key == K_d:
                x += 20 
            if event.key == K_w:
                y -= 20 
            if event.key == K_s:
                y += 20
        '''
    
    if pygame.key.get_pressed()[K_a]: # caso aperte e segure a tecla a
            x -= 10
    if pygame.key.get_pressed()[K_d]: # caso aperte e segure a tecla d
            x += 10  
    if pygame.key.get_pressed()[K_w]: # caso aperte e segure a tecla w
            y -= 10 
    if pygame.key.get_pressed()[K_s]: # caso aperte e segure a tecla s
            y += 10

    ret_branco = pygame.draw.rect(tela, (255, 255, 255), (x, y, 50, 50)) # função para desenhar um retângulo, o primeiro parâmetro é onde ele será desenhado, o segundo as cores, o terceiro a posição junto com seu tamanho e largura
    ret_vermelho = pygame.draw.rect(tela, (255, 0, 0), (x_vermelho, y_vermelho, 20, 20))
    # pygame.draw.circle(tela, (255, 0, 0), (320, 180), 50)
    # pygame.draw.line(tela, (255, 255, 255), (390, 0), (390, 480), 5) 

    if ret_branco.colliderect(ret_vermelho): # função verifica colisão de retângulo
          x_vermelho = randint(100, 1180)
          y_vermelho = randint(100, 620)
          pontos += 1

    tela.blit(texto_formatado, (950, 40))
    if y >= altura: #quando o objeto sair da tela, ele reaparece no topo
        y = 0
    if y < -10:
        y = altura
    if x >= largura:
          x = 0
    if x < 0:
          x = largura
    
    pygame.display.update() # função para atualizar a cada interação do loop principal