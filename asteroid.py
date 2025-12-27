from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(surface=screen, color="white", center=self.position, radius=self.radius, width=LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")

            random_rotation = random.uniform(20, 50)
            new_vel_1 = self.velocity.rotate(random_rotation)
            new_vel_2 = self.velocity.rotate(-random_rotation)

            new_radius = self.radius - ASTEROID_MIN_RADIUS

            asteroid_1 = Asteroid(x=self.position.x, y=self.position.y, radius=new_radius)
            asteroid_2 = Asteroid(x=self.position.x, y=self.position.y, radius=new_radius)

            asteroid_1.velocity = new_vel_1 * 1.2
            asteroid_2.velocity = new_vel_2 * 1.2


