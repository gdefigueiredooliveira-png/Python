import pygame
import random

pygame.init()

# Tela
largura = 1920
altura = 1080
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Jogo da Cobrinha")

# Cores
preto = (0, 0, 0)
verde = (0, 255, 0)
vermelho = (255, 0, 0)

# Relógio
clock = pygame.time.Clock()

# Cobra
tamanho = 10
x = largura // 2
y = altura // 2
dx = tamanho
dy = 0

cobra = []
comprimento = 1

# Comida
comida_x = random.randrange(0, largura, tamanho)
comida_y = random.randrange(0, altura, tamanho)

rodando = True

while rodando:

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_LEFT:
                dx = -tamanho
                dy = 0
            elif evento.key == pygame.K_RIGHT:
                dx = tamanho
                dy = 0
            elif evento.key == pygame.K_UP:
                dy = -tamanho
                dx = 0
            elif evento.key == pygame.K_DOWN:
                dy = tamanho
                dx = 0

    x += dx
    y += dy

    if x < 0 or x >= largura or y < 0 or y >= altura:
        rodando = False

    tela.fill(preto)

    pygame.draw.rect(tela, vermelho, (comida_x, comida_y, tamanho, tamanho))

    cabeca = [x, y]
    cobra.append(cabeca)

    if len(cobra) > comprimento:
        del cobra[0]

    for parte in cobra[:-1]:
        if parte == cabeca:
            rodando = False

    for parte in cobra:
        pygame.draw.rect(tela, verde, (parte[0], parte[1], tamanho, tamanho))

    if x == comida_x and y == comida_y:
        comida_x = random.randrange(0, largura, tamanho)
        comida_y = random.randrange(0, altura, tamanho)
        comprimento += 1

    pygame.display.update()
    clock.tick(15)

pygame.quit()