import pygame
from circleshape import CircleShape
from shot import Shot
from constants import *
from powerups import Boost

b = Boost



class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.timer = 0
        self.grace_period = 0
        self.lives = 3 
        self.power_up_multiplier = [1, 1]
        self.power_up_timer = 0
        
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), 2)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt):
        keys = pygame.key.get_pressed()
        self.timer -= dt
        self.grace_period -= dt 
        self.power_up_timer -= dt
        self.power_up_check()

        if keys[pygame.K_a]:
            self.rotate(-dt)

        if keys[pygame.K_d]:
            self.rotate(dt)

        if keys[pygame.K_w]:
            self.move(dt, self.power_up_multiplier[0])

        if keys[pygame.K_s]:
            self.move(-dt)

        if keys[pygame.K_SPACE]:
            self.shoot(self.power_up_multiplier[1])

    def move(self, dt, multiplier=1):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += (forward * PLAYER_SPEED * dt) * multiplier

    def shoot(self, multiplier=1):
        if self.timer <= 0:
            shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
            forward = pygame.Vector2(0, 1).rotate(self.rotation)
            shot.velocity += forward * PLAYER_SHOOT_SPEED
            self.timer = PLAYER_SHOOT_COOLDOWN / multiplier

    def take_damage(self, damage):
        if self.grace_period <= 0:
            self.lives -= damage
            self.grace_period = PLAYER_GRACE_PERIOD
        if self.lives <= 0:
            return True
        
    def power_up(self, power_up_type, dt):
        if power_up_type == 1:
            self.power_up_multiplier[0] = 2
        elif power_up_type == 2:
            self.power_up_multiplier[1] = 2        

    def power_up_check(self):
        if self.power_up_timer <= 0:
            self.power_up_timer = BOOST_LIFE  
            for n in range(0, len(self.power_up_multiplier) - 1):
                self.power_up_multiplier[n] = 1 
        








