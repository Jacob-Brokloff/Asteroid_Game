import pygame
from circleshape import CircleShape

class Shot(CircleShape):
        def __init__(self, x, y, radius):
            super().__init__(x, y, radius)
            self.rect = pygame.Rect(self.position.x - self.radius, self.position.y - self.radius, self.radius * 2, self.radius * 2)

        def draw(self, screen):
            pygame.draw.circle(screen, "white", tuple(self.position), self.radius)

        def update(self, dt):
            self.position += self.velocity * dt
            self.rect.center = (self.position.x, self.position.y) 
