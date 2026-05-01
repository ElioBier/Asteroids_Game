import pygame
from circleshape import*
from constants import*
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
            pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
           self.position += (self.velocity * dt)

    def split(self):
           self.kill()
           if  self.radius == ASTEROID_MIN_RADIUS:
                 return
           else:
                 log_event("asteroid_split")
                 angel = random.uniform(20, 50)
                 velocity1 = self.velocity.rotate(angel)
                 velocity2 = self.velocity.rotate(-angel)
                 radius = self.radius - ASTEROID_MIN_RADIUS

                 asteroid1 = Asteroid(self.position.x, self.position.y, radius)
                 asteroid1.velocity = 1.2 * velocity1

                 asteroid2 = Asteroid(self.position.x, self.position.y, radius)
                 asteroid2.velocity = 1.2 * velocity2