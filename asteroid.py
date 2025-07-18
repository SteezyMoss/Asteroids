import pygame
import random
from circleshape import CircleShape
from rock import Rock
from constants import *


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.x = x
        self.y = y
        self.radius = radius
        

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, width=2)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            self.explode()
            return True
        
        new_direction = random.uniform(20, 50)
        
        new_vel1 = self.velocity.rotate(new_direction)
        new_vel2 = self.velocity.rotate(-new_direction)
        
        asteroid1 = Asteroid(self.position.x, self.position.y, (self.radius - ASTEROID_MIN_RADIUS))
        asteroid2 = Asteroid(self.position.x, self.position.y, (self.radius - ASTEROID_MIN_RADIUS))

        asteroid1.velocity = new_vel1
        asteroid2.velocity = new_vel2 * 1.2

    def explode(self):
        for n in range(0,20):
            new_direction = random.uniform(0, 360)
            new_vel = self.velocity.rotate(new_direction)
            rock = Rock(self.position.x, self.position.y, ROCK_RADIUS)
            rock.velocity = new_vel * 3