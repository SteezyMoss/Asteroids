import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()
    screen = pygame.display.set_mode(size=(SCREEN_WIDTH, SCREEN_HEIGHT))
    font = pygame.font.SysFont(None, 32)

    clock = pygame.time.Clock()
    dt = 0
    last_hit = 0
    next_hit = 9999

    x = SCREEN_WIDTH / 2.2
    y = SCREEN_HEIGHT / 1.05
 
    updatables = pygame.sprite.Group()
    drawables = pygame.sprite.Group()
    asteroids = pygame.sprite.Group() 
    shots = pygame.sprite.Group()

    Player.containers = (updatables, drawables)
    Asteroid.containers = (asteroids, updatables, drawables)
    AsteroidField.containers = (updatables)
    Shot.containers = (updatables, drawables, shots)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()
    score = 0
    lives = 3

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatables.update(dt)

        screen.fill((0,0,0))

        score_text = font.render((f"Score: {score}"), True, "white")
        screen.blit(score_text, (x,y))

        lives_text = font.render((f"Lives Remaining: {lives}"), True, "white")
        screen.blit(lives_text, (x-575,y))

        for drawable in drawables:
            drawable.draw(screen)

        for asteroid in asteroids:
            if asteroid.collision_check(player):
                last_hit = pygame.time.get_ticks()
                if last_hit > next_hit + 3000 and lives >= 0:
                    lives -= 1
                    next_hit = last_hit
                if lives == 0:
                    print("Game over!")
                    return
            for shot in shots:
                if asteroid.collision_check(shot):
                    score += 1
                    asteroid.split()
                    shot.kill()

        pygame.display.flip()
        dt = clock.tick() / 1000
        clock.tick(60)

            

if __name__ == "__main__":
    main()


