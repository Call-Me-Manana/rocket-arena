import pygame
import random

class PowerUp:
    TYPES = ['health', 'speed', 'bigbullet', 'shield']

    def __init__(self, x=None, y=None):
        self.type = random.choice(PowerUp.TYPES)
        self.x = x if x is not None else random.randint(50, 750)
        self.y = y if y is not None else random.randint(50, 550)
        self.radius = 15
        self.color = self.get_color()

    def get_color(self):
        if self.type == 'health':
            return (0, 255, 0) # зеленый
        elif self.type == 'speed':
            return (0, 0, 255) # синий
        elif self.type == 'bigbullet':
            return (255, 0, 0) # красный
        elif self.type == 'shield':
            return (255, 255, 0) # желтый

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)
