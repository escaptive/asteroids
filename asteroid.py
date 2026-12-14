import circleshape, pygame, random
from logger import log_event
from constants import (
    LINE_WIDTH,
    ASTEROID_MIN_RADIUS
    )

class Asteroid(circleshape.CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            pass
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            vel1, vel2 = self.velocity.rotate(angle), self.velocity.rotate(0 - angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            new_asteroid_1 = Asteroid(self.position[0], self.position[1], new_radius)
            new_asteroid_1.velocity = vel1 * 1.2
            new_asteroid_2 = Asteroid(self.position[0], self.position[1], new_radius)
            new_asteroid_2.velocity = vel2 * 1.2