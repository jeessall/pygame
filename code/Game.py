import numpy as np
import pygame
import time
from code.Menu import Menu

class Game:
    def __init__(self):
        # inicia o game
        pygame.init()
        
        # variável para abrir a janela que vamos trabalhar
        self.window = pygame.display.set_mode(size=(800, 600))

    def run(self, ):
        while True:
            menu = Menu(self.window)
            menu.run()
           
        #criar um loop pass para o jogo não fechar
        while True:
        #chegacar todos os eventos
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit() #fecha a janela
                    quit() #fecha o pygame