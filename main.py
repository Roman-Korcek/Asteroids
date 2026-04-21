import pygame

from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    time = pygame.time.Clock()
    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    AsteroidField.containers = (updatable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)
    asteriod_field = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    dt = 0

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        time.tick(60)
        dt = time.tick(60) / 1000
        screen.fill("black")

        updatable.update(dt)

        for item in drawable:
            item.draw(screen)
        
        pygame.display.flip()

    print("Starting Asteroids with pygame version: VERSION")
    print(F"Screen width: {SCREEN_WIDTH} and Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
