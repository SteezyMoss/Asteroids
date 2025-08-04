import pygame
import random
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from rock import Rock
from powerups import *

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
    player_state = pygame.sprite.Group()
    boosts = pygame.sprite.Group()

    Player.containers = (updatables, drawables, player_state)
    Asteroid.containers = (asteroids, updatables, drawables)
    AsteroidField.containers = (updatables)
    Shot.containers = (updatables, drawables, shots)
    Rock.containers = (updatables, drawables)
    Boost.containers = (updatables, drawables, boosts)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()
    score = 0

    while player_state:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatables.update(dt)

        screen.fill((0,0,0))

        score_text = font.render((f"Score: {score}"), True, "white")
        st_pos = score_text.get_rect(center=((SCREEN_WIDTH / 2, SCREEN_HEIGHT / 1.035)))
        screen.blit(score_text, st_pos)

        lives_text = font.render((f"Lives Remaining: {player.lives}"), True, "white")
        screen.blit(lives_text, (x-575,y))

        for drawable in drawables:
            drawable.draw(screen)

        for asteroid in asteroids:
            if asteroid.collision_check(player):
                if player.take_damage(1):
                    player.kill()
                
            for shot in shots:
                if asteroid.collision_check(shot):
                    score += 1
                    shot.kill()
                    if asteroid.split():
                        score += 9

        for boost in boosts: 
            if boost.collision_check(player):
                player.power_up(random.randint(1,2), dt)
                boost.kill()

        pygame.display.flip()
        dt = clock.tick() / 1000
        clock.tick(144)

    else:
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return

            updatables.update(dt)

            screen.fill((0,0,0))
            game_over_text = font.render((f"GAME OVER! Final Score: {score}"), True, "red")
            got_pos = game_over_text.get_rect(center=((SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)))
            screen.blit(game_over_text, got_pos)

            pygame.display.flip()
            dt = clock.tick() / 1000
            clock.tick(60)

            

if __name__ == "__main__":
    main()


