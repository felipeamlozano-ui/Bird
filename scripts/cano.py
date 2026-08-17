import pygame
import random
from scripts.recursos import Recursos

class Cano:
    def __init__(self, tela, x):
        self.tela = tela
        # Puxa do cache (Asset Manager)
        self.imagem = Recursos.get_imagem('assets/cano.png')
        self.altura_base = random.randint(100, 250)
        
        self.x = float(x)
        self.distancia = 60 # Abertura para o pássaro passar
        
        self.cano_cima = self.altura_base - self.imagem.get_height() - self.distancia
        self.cano_baixo = self.altura_base + self.distancia
        
        self.velocidade = 150 # pixels por segundo

    def atualizar(self, dt):
        self.x -= self.velocidade * dt

    def desenhar(self):
        imagem_invertida = pygame.transform.flip(self.imagem, False, True)
        self.tela.blit(imagem_invertida, (int(self.x), int(self.cano_cima)))
        self.tela.blit(self.imagem, (int(self.x), int(self.cano_baixo)))

    def detectarColisao(self, rectJogador):
        rectCanoCima = pygame.Rect((self.x, self.cano_cima), self.imagem.get_size())
        rectCanoBaixo = pygame.Rect((self.x, self.cano_baixo), self.imagem.get_size())

        if rectJogador.colliderect(rectCanoCima) or rectJogador.colliderect(rectCanoBaixo):
            return True
        return False
        
    def saiu_da_tela(self):
        return self.x < -self.imagem.get_width()
