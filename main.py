import pygame

from player import Player, Shot 
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import *

pygame.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

def main():
    print('Starting Asteroids!')
    print(f'Screen width: {SCREEN_WIDTH}')
    print(f'Screen height: {SCREEN_HEIGHT}')


    updateable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updateable, drawable)

    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updateable, drawable)

    AsteroidField.containers = (updateable)

    shots = pygame.sprite.Group()
    Shot.containers = (shots, updateable, drawable)

    game_clock = pygame.time.Clock()
    dt = 0
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()
    ##
    ##  GAME LOOP
    ##
    
    i = 0
    
    while i == 0:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill('black')
        updateable.update(dt)
        for item in asteroids:
            for bullet in shots:
               if item.collision(bullet):
                bullet.kill()
                item.split()
            if item.collision(player):
               print('Game Over!')
               pygame.QUIT
               return
        for item in drawable:
            item.draw(screen)
        pygame.display.flip()
        # delta time in miliseconds
        dt = game_clock.tick(60)/1000

if __name__ == "__main__":
    main()
