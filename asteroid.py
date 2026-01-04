import random

import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        split_angle = random.uniform(20, 50)
        new_child_radius = self.radius - ASTEROID_MIN_RADIUS

        child_1 = Asteroid(
            x=self.position.x, y=self.position.y, radius=new_child_radius
        )
        child_2 = Asteroid(
            x=self.position.x, y=self.position.y, radius=new_child_radius
        )

        child_1.velocity = self.velocity.rotate(split_angle) * 1.2
        child_2.velocity = self.velocity.rotate(-split_angle) * 1.2

    def draw(self, screen):
        pygame.draw.circle(
            surface=screen,
            color="white",
            center=self.position,
            radius=self.radius,
            width=LINE_WIDTH,
        )

    def update(self, dt):
        self.position += self.velocity * dt
