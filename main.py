import pygame

from constants import *

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

def main():
    print('Starting Asteroids!')
    print(f'Screen width: {SCREEN_WIDTH}')
    print(f'Screen height: {SCREEN_HEIGHT}')

    game_clock = pygame.time.Clock()
    dt = 0

    ##
    ##  GAME LOOP
    ##
    
    i = 0
    
    while i == 0:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill('black')
        pygame.display.flip()
        # delta time in miliseconds
        dt = game_clock.tick(60)/1000

if __name__ == "__main__":
    main()
