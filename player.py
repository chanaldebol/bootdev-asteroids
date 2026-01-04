import sys

import pygame

from circleshape import CircleShape
from constants import (
    LINE_WIDTH,
    PLAYER_RADIUS,
    PLAYER_SHOOT_COOLDOWN,
    PLAYER_SHOOT_SPEED,
    PLAYER_SPEED,
    PLAYER_TURN_SPEED,
    SHOT_RADIUS,
)
from shot import Shot


def unit_vector():
    return pygame.Vector2(0, 1)


class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shoot_cooldown = 0

    # TODO: using a time delta here feels wrong... Should probably be refactored to rotate a certain
    # number of degrees, to be calculated by the caller
    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt):
        rotated_vector = unit_vector().rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def shoot(self):
        shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
        shot.velocity = unit_vector().rotate(self.rotation) * PLAYER_SHOOT_SPEED

    def update(self, dt):
        keys = pygame.key.get_pressed()

        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= dt

        # TODO: Configurable keymapping
        # kind of bogus. See TODO on rotate()
        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE] and self.shoot_cooldown <= 0:
            self.shoot()
            self.shoot_cooldown = PLAYER_SHOOT_COOLDOWN
        if keys[pygame.K_ESCAPE]:
            sys.exit()

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius  # pyright: ignore[reportOperatorIssue]
        b = self.position - forward * self.radius - right  # pyright: ignore[reportOperatorIssue]
        c = self.position - forward * self.radius + right  # pyright: ignore[reportOperatorIssue]
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(
            screen, color="white", points=self.triangle(), width=LINE_WIDTH
        )
