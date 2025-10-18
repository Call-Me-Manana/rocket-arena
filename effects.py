import pygame
import random

class Explosion:
    def __init__(self, x, y, color, duration=15):
        self.x = x
        self.y = y
        self.color = color
        self.duration = duration  # количество кадров эффекта
        self.age = 0

    def update(self):
        self.age += 1

    def draw(self, screen):
        # рисуем круг, который уменьшается с возрастом
        radius = max(1, int(20 * (1 - self.age / self.duration)))
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), radius)

    def is_alive(self):
        return self.age < self.duration
