import pygame
import math
import random

pygame.init()

LARGURA = 1400
ALTURA = 900

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Mini Planetário")

clock = pygame.time.Clock()
fonte = pygame.font.SysFont("arial", 20)

zoom = 1.0
angulo = 0

# Nave
nave_x = 260
nave_y = 0
vx = 0
vy = 0

texto_info = ""

planetas = [
    {"nome":"Mercúrio","dist":70,"raio":5,"cor":(170,170,170),"vel":4},
    {"nome":"Vênus","dist":100,"raio":8,"cor":(240,210,130),"vel":3},
    {"nome":"Terra","dist":150,"raio":10,"cor":(80,140,255),"vel":2.5},
    {"nome":"Marte","dist":200,"raio":8,"cor":(220,80,60),"vel":2},
    {"nome":"Júpiter","dist":280,"raio":20,"cor":(220,180,120),"vel":1.2},
    {"nome":"Saturno","dist":370,"raio":18,"cor":(220,200,140),"vel":0.9},
    {"nome":"Urano","dist":470,"raio":14,"cor":(140,220,255),"vel":0.7},
    {"nome":"Netuno","dist":560,"raio":13,"cor":(60,100,255),"vel":0.5}
]

informacoes = {
    "Mercúrio":"Planeta mais próximo do Sol.",
    "Vênus":"O planeta mais quente.",
    "Terra":"Nosso planeta.",
    "Marte":"Conhecido como planeta vermelho.",
    "Júpiter":"Maior planeta do Sistema Solar.",
    "Saturno":"Possui grandes anéis.",
    "Urano":"Gira praticamente de lado.",
    "Netuno":"Planeta mais distante."
}

estrelas = [
    (
        random.randint(0, LARGURA),
        random.randint(0, ALTURA)
    )
    for _ in range(500)
]

asteroides = []

for _ in range(100):
    asteroides.append({
        "dist": random.randint(620, 700),
        "angulo": random.randint(0, 360),
        "vel": random.uniform(0.1, 0.4)
    })

cometa = 0

rodando = True

while rodando:

    clock.tick(60)

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            rodando = False

        if evento.type == pygame.MOUSEWHEEL:
            zoom += evento.y * 0.1
            zoom = max(0.3, min(zoom, 3))

        if evento.type == pygame.MOUSEBUTTONDOWN:

            mx, my = pygame.mouse.get_pos()

            for p in planetas:

                x = LARGURA//2 + math.cos(
                    math.radians(angulo*p["vel"])
                ) * p["dist"] * zoom

                y = ALTURA//2 + math.sin(
                    math.radians(angulo*p["vel"])
                ) * p["dist"] * zoom

                dist = math.hypot(mx-x, my-y)

                if dist < p["raio"] * zoom + 5:
                    texto_info = informacoes[p["nome"]]

    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_LEFT]:
        vx -= 0.05

    if teclas[pygame.K_RIGHT]:
        vx += 0.05

    if teclas[pygame.K_UP]:
        vy -= 0.05

    if teclas[pygame.K_DOWN]:
        vy += 0.05

    # Gravidade do Sol
    dx = -nave_x
    dy = -nave_y

    dist_sol = max(50, math.hypot(dx, dy))

    grav = 0.02

    vx += dx / dist_sol * grav
    vy += dy / dist_sol * grav

    nave_x += vx
    nave_y += vy

    tela.fill((0, 0, 15))

    # Estrelas
    for e in estrelas:
        pygame.draw.circle(tela, (255,255,255), e, 1)

    cx = LARGURA // 2
    cy = ALTURA // 2

    # Sol
    pygame.draw.circle(
        tela,
        (255,220,0),
        (cx, cy),
        int(30*zoom)
    )

    jupiter_pos = None
    terra_pos = None

    for p in planetas:

        pygame.draw.circle(
            tela,
            (60,60,60),
            (cx, cy),
            int(p["dist"]*zoom),
            1
        )

        x = cx + math.cos(
            math.radians(angulo*p["vel"])
        ) * p["dist"] * zoom

        y = cy + math.sin(
            math.radians(angulo*p["vel"])
        ) * p["dist"] * zoom

        pygame.draw.circle(
            tela,
            p["cor"],
            (int(x), int(y)),
            max(2, int(p["raio"]*zoom))
        )

        nome = fonte.render(
            p["nome"],
            True,
            (255,255,255)
        )

        tela.blit(nome, (x+10, y))

        if p["nome"] == "Terra":
            terra_pos = (x, y)

        if p["nome"] == "Júpiter":
            jupiter_pos = (x, y)

        # Anéis de Saturno
        if p["nome"] == "Saturno":
            pygame.draw.ellipse(
                tela,
                (200,180,120),
                (
                    x-35*zoom,
                    y-15*zoom,
                    70*zoom,
                    30*zoom
                ),
                2
            )

    # Lua da Terra
    if terra_pos:

        lx = terra_pos[0] + math.cos(
            math.radians(angulo*5)
        ) * 20 * zoom

        ly = terra_pos[1] + math.sin(
            math.radians(angulo*5)
        ) * 20 * zoom

        pygame.draw.circle(
            tela,
            (220,220,220),
            (int(lx), int(ly)),
            3
        )

    # Luas de Júpiter
    if jupiter_pos:

        for i in range(4):

            lx = jupiter_pos[0] + math.cos(
                math.radians(angulo*2 + i*90)
            ) * (25+i*8) * zoom

            ly = jupiter_pos[1] + math.sin(
                math.radians(angulo*2 + i*90)
            ) * (25+i*8) * zoom

            pygame.draw.circle(
                tela,
                (220,220,220),
                (int(lx), int(ly)),
                3
            )

    # Asteroides
    for a in asteroides:

        a["angulo"] += a["vel"]

        x = cx + math.cos(
            math.radians(a["angulo"])
        ) * a["dist"] * zoom

        y = cy + math.sin(
            math.radians(a["angulo"])
        ) * a["dist"] * zoom

        pygame.draw.circle(
            tela,
            (140,140,140),
            (int(x), int(y)),
            2
        )

    # Cometa
    cometa += 0.4

    x = cx + math.cos(
        math.radians(cometa)
    ) * 850

    y = cy + math.sin(
        math.radians(cometa)
    ) * 300

    pygame.draw.circle(
        tela,
        (255,255,255),
        (int(x), int(y)),
        4
    )

    pygame.draw.line(
        tela,
        (150,200,255),
        (x-40, y),
        (x, y),
        2
    )

    # Nave
    nx = cx + nave_x * zoom
    ny = cy + nave_y * zoom

    pygame.draw.polygon(
        tela,
        (255,255,255),
        [
            (nx, ny-10),
            (nx-8, ny+8),
            (nx+8, ny+8)
        ]
    )

    info = fonte.render(
        "Setas: mover nave | Roda do mouse: zoom",
        True,
        (255,255,255)
    )

    tela.blit(info, (10, 10))

    texto = fonte.render(
        texto_info,
        True,
        (255,255,0)
    )

    tela.blit(texto, (10, 40))

    angulo += 1

    pygame.display.update()

pygame.quit()