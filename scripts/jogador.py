import pygame
from scripts.recursos import Recursos

class Jogador:
    def __init__(self, tela, x, y):
        self.posicao = [x, y]
        self.tamanho = (32, 32) # tamanho desejado
        self.rect = pygame.Rect(self.posicao, self.tamanho)

        self.contador = 0
        self.imagemAtual = 0
        self.tela = tela
        self.listaImagens = []

        # Utilizando o Asset Manager (Recursos) para cache das imagens
        for i in range(3):
            caminho = f'assets/passaro-{i}.png'
            imagem = Recursos.get_imagem(caminho, self.tamanho)
            self.listaImagens.append(imagem)

        # Física adaptada para pixels por segundo
        self.velocidadeAtual = 0
        self.gravidade = 900    # pixels por segundo ao quadrado
        self.velocidadeMaxima = 450
        self.forcaPulo = -300

    def desenhar(self, dt):
        self.contador += dt # soma dt no contador
        if self.contador > 0.1: # a cada 0.1 segundos troca a imagem (animação 10fps)
            self.contador = 0
            self.imagemAtual = (self.imagemAtual + 1) % 3

        imagem_base = self.listaImagens[self.imagemAtual]
        
        # Rotaciona a imagem baseado na velocidadeAtual para dar um efeito visual incrível
        # Mapeia a velocidade para um ângulo: subindo (-) rotaciona pra cima (+), caindo (+) rotaciona pra baixo (-)
        angulo = -self.velocidadeAtual * 0.1
        # Limita a rotação máxima
        angulo = max(min(angulo, 25), -60)
        
        imagem_rotacionada = pygame.transform.rotate(imagem_base, angulo)
        
        # Ajusta a posição para o centro após a rotação
        nova_rect = imagem_rotacionada.get_rect(center=self.rect.center)
        
        self.tela.blit(imagem_rotacionada, nova_rect.topleft)

    def atualizar(self, dt):
        # Adiciona gravidade (aceleração * tempo)
        self.velocidadeAtual = min(self.velocidadeAtual + self.gravidade * dt, self.velocidadeMaxima)
        # Move a posição Y baseado na velocidade
        self.posicao[1] += self.velocidadeAtual * dt
        
        self.rect.topleft = (int(self.posicao[0]), int(self.posicao[1]))

        self.teclas = pygame.key.get_pressed()
        if self.teclas[pygame.K_SPACE]:
            # Força o pulo instantaneamente mudando a velocidade vertical
            self.velocidadeAtual = self.forcaPulo

    def getRect(self):
        return self.rect
