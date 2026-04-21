from constants import SHOT_RADIUS, LINE_WIDTH
from circleshape import CircleShape
import pygame


class Shot(CircleShape):
    def __init__(self, position, velocity):
        super().__init__(position.x, position.y, SHOT_RADIUS)
        self.velocity = velocity
    
    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius, LINE_WIDTH)  

    def update(self, dt):
        self.position += self.velocity * dt
        