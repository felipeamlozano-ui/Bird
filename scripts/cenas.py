import pygame
from scripts.cano import Cano
from scripts.jogador import Jogador
from scripts.interfaces import Texto
from scripts.interfaces import Botao

class Partida:
    def __init__(self, tela):
        self.tela = tela
        self.jogador = Jogador(tela, 100, 100)
        
        # Gerenciamento de múltiplos canos
        self.canos = []
        self.timer_cano = 0 # Temporizador para spawnar canos
        self.intervalo_spawn = 1.5 # Segundos entre um cano e outro
        
        # Adiciona o primeiro cano
        self.canos.append(Cano(tela, tela.get_width()))
        
        self.estado = "partida"
        self.pontosValor = 0
        self.contador_pontos = 0
        self.pontosTexto = Texto(tela, str(self.pontosValor), 10, 10, (255, 255, 255), 40)

    def atualizar(self, dt):
        self.estado = "partida"
        
        # Atualiza física do jogador
        self.jogador.atualizar(dt)

        # Spawn de novos canos com o tempo
        self.timer_cano += dt
        if self.timer_cano > self.intervalo_spawn:
            self.canos.append(Cano(self.tela, self.tela.get_width()))
            self.timer_cano = 0
            
        # Lógica de pontuação: 1 ponto por cada cano que passou (simulação pelo tempo)
        # Mais confiável seria checar a posição X do cano, mas manteremos o tempo para simplificar,
        # ajustando a taxa de ganho baseada no spawn
        self.contador_pontos += dt
        if self.contador_pontos > self.intervalo_spawn:
            self.pontosValor += 1
            self.contador_pontos = 0
            self.pontosTexto.atualizarTexto(str(self.pontosValor))

        # Atualiza canos e checa colisão
        for cano in self.canos:
            cano.atualizar(dt)
            if cano.detectarColisao(self.jogador.getRect()):
                self.estado = "game_over"

        # Remove canos que saíram da tela
        self.canos = [cano for cano in self.canos if not cano.saiu_da_tela()]
        
        # Checa colisão com o chão (y > 350)
        if self.jogador.posicao[1] > 318: # 350 (chão) - 32 (tamanho)
            self.estado = "game_over"

        # Desenha os elementos
        self.jogador.desenhar(dt)
        for cano in self.canos:
            cano.desenhar()
            
        self.pontosTexto.desenhar()

        return self.estado

    def resetar(self):
        # Reinicia os atributos quando jogar novamente
        self.jogador = Jogador(self.tela, 100, 100)
        self.canos = [Cano(self.tela, self.tela.get_width())]
        self.timer_cano = 0
        self.pontosValor = 0
        self.contador_pontos = 0
        self.pontosTexto.atualizarTexto(str(self.pontosValor))
        self.estado = "partida"

class Menu:
    def __init__(self, tela):
        self.tela = tela
        self.titulo = Texto(tela, "FlappyBird - PRO", 100, 20, (255, 255, 255), 50)
        self.estado = "menu"
        self.botao_jogar = Botao(tela, "Jogar", 100, 100, 50, (200, 0, 0), (255, 255, 255))

    def atualizar(self, dt):
        self.estado = "menu"
        self.titulo.desenhar()
        self.botao_jogar.desenhar()

        if self.botao_jogar.get_click():
            self.estado = "partida"
        return self.estado

class GameOver:
    def __init__(self, tela):
        self.tela = tela
        self.titulo = Texto(tela, "GAME OVER", 180, 100, (200, 0, 0), 60)
        self.botao_voltar = Botao(tela, "Voltar ao Menu", 160, 200, 40, (0, 0, 0), (255, 255, 255))
        self.estado = "game_over"
        
    def atualizar(self, dt, pontos=0):
        self.estado = "game_over"
        
        # Fundo escurecido semi-transparente
        s = pygame.Surface((self.tela.get_width(), self.tela.get_height()))
        s.set_alpha(10) # Acumula aos poucos para um efeito legal de escurecer
        s.fill((0, 0, 0))
        self.tela.blit(s, (0, 0))
        
        self.titulo.desenhar()
        self.botao_voltar.desenhar()
        
        if self.botao_voltar.get_click():
            # Atraso rápido pra evitar clicks acidentais logo que morre
            pygame.time.delay(200)
            self.estado = "menu"
            
        return self.estado
