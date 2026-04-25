import pygame
import sys

from circleshape import CircleShape
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
from shot import Shot


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    time = pygame.time.Clock()
    shots = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Shot.containers = (shots, drawable, updatable)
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

        for i in asteroids:
            if i.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        for i in asteroids:
            for a in shots:
                if i.collides_with(a):
                    log_event("asteroid_shot")
                    i.split()
                    a.kill()

        
        pygame.display.flip()

    print("Starting Asteroids with pygame version: VERSION")
    print(F"Screen width: {SCREEN_WIDTH} and Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
