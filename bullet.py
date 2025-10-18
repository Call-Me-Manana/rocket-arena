import pygame
import math
from config import *

class Bullet:
    def __init__(self, x, y, angle, color, big=False):
        self.x = x
        self.y = y
        self.angle = angle
        self.speed = 10
        self.color = color
        self.radius = 5 if not big else 10
        self.alive = True

    def update(self):
        # Двигаем пулю
        self.x += math.cos(math.radians(self.angle)) * self.speed
        self.y += math.sin(math.radians(self.angle)) * self.speed

        # Удаляем пулю, если она вышла за экран
        if self.x < 0 or self.x > WIDTH or self.y < 0 or self.y > HEIGHT:
            self.alive = False

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)
