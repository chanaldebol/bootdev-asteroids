import pygame

from circleshape import CircleShape
from constants import LINE_WIDTH


# TODO: Probably Shot and Asteroid should be some kind of "InertialCircleShape" class to avoid duplicating code for draw and update
class Shot(CircleShape):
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
