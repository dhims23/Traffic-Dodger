import pygame
import os
from game import Game

def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    game = Game()
    game.run()
    pygame.quit()

if __name__ == "__main__":
    main()
