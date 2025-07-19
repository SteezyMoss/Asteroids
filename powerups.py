import pygame
from circleshape import CircleShape
from constants import *


def speed_boost():
    return 2 


class Boost(CircleShape): 

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.life_timer = 0    
        self.speed_multi = 2 

    def draw(self, screen):
        pygame.draw.circle(screen, "green", self.position, BOOST_RADIUS, width=2)


    def update(self, dt):
        self.life_timer += dt 
        if self.life_timer > BOOST_LIFE:
            self.life_timer = 0
            self.kill()
 



