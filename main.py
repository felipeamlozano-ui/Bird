import pygame
import sys
from scripts.cenas import Partida, Menu, GameOver

pygame.init()

tamanhoTela = [600, 400]
tela = pygame.display.set_mode(tamanhoTela)
pygame.display.set_caption("FlappyBird Clone - Nível Pro")
relogio = pygame.time.Clock()
corFundo = (86, 148, 214)

listaCenas = {
    'partida': Partida(tela),
    'menu': Menu(tela),
    'game_over': GameOver(tela)
}

cenaAtual = 'menu'

# Variável para o chão em movimento (Efeito paralaxe)
chao_x = 0
chao_velocidade = 150 # pixels por segundo

while True:
    # Calcula o delta time (tempo decorrido desde o último frame) limitando a 60 fps
    dt = relogio.tick(60) / 1000.0
    
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
    # Preenche o fundo apenas se não estiver no game over
    # (para dar o efeito da tela escurecendo na partida perdida)
    if cenaAtual != 'game_over':
        tela.fill(corFundo)

        # Move o chão
        chao_x -= chao_velocidade * dt
        if chao_x <= -40:
            chao_x = 0
            
        # Desenha o chão no fundo (paralaxe)
        pygame.draw.rect(tela, (222, 216, 149), (0, 350, tela.get_width(), 50))
        for i in range(0, tela.get_width() + 40, 40):
            pygame.draw.line(tela, (115, 191, 46), (i + chao_x, 350), (i + chao_x - 20, 400), 5)
        
    # Salva qual era a cena antes de atualizar
    cenaAnterior = cenaAtual
    
    # Atualiza a cena atual
    if cenaAtual == 'game_over':
        cenaAtual = listaCenas[cenaAtual].atualizar(dt, listaCenas['partida'].pontosValor)
    else:
        cenaAtual = listaCenas[cenaAtual].atualizar(dt)
        
    # Se a cena mudou de menu para partida, reseta a partida
    if cenaAnterior == 'menu' and cenaAtual == 'partida':
        listaCenas['partida'].resetar()

    pygame.display.flip()
