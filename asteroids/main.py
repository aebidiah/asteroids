import pygame
import sys
from constants import *
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0.0

    score = 0
    font = pygame.font.Font(None, 32)
    score_display = font.render(f"SCORE: {score}", True, (255, 255, 255))
    score_rect = score_display.get_rect(topleft=(5,5))

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Asteroid.containers = {updatable, drawable, asteroids}
    Player.containers = {updatable, drawable}
    AsteroidField.containers = {updatable}
    Shot.containers = {updatable, drawable, shots}

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        dt = clock.tick(60) / 1000

        screen.fill("black")

        updatable.update(dt)
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    score += asteroid.radius / ASTEROID_MIN_RADIUS
                    asteroid.split()
                    shot.hit()
        for entity in drawable:
            entity.draw(screen)

        #score.draw(screen)
        score += dt
        score_display = font.render(f"SCORE: {score:.0f}", True, (255,255,255))
        screen.blit(score_display, score_rect)

        pygame.display.flip()

if __name__ == "__main__":
    main()
