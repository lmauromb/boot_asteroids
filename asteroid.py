from logger import log_event
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
import pygame
import random
from circleshape import CircleShape


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen, color="white"):
        pygame.draw.circle(screen, color, self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius == ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")

        rand = random.uniform(20, 50)

        a1_velocity = self.velocity.rotate(rand)
        a2_velocity = self.velocity.rotate(-rand)

        new_radius = self.radius - ASTEROID_MIN_RADIUS

        x, y = self.position
        a1 = Asteroid(x, y, new_radius)
        a1.velocity = a1_velocity
        a2 = Asteroid(x, y, new_radius)
        a2.velocity = a2_velocity

        a1.update(1.2)
        a2.update(1.2)
