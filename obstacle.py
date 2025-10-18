import pygame
import random
from config import WIDTH, HEIGHT

def generate_obstacles(num_blocks=5, rockets=[]):
    obstacles = []
    for _ in range(num_blocks):
        while True:  # пока не найдём подходящее место
            w = random.randint(50, 150)
            h = random.randint(30, 100)
            x = random.randint(0, WIDTH - w)
            y = random.randint(0, HEIGHT - h)
            new_rect = pygame.Rect(x, y, w, h)

            # проверяем пересечение с ракетами
            overlap = False
            for r in rockets:
                rocket_rect = pygame.Rect(r.x - r.size, r.y - r.size,
                                          r.size*2, r.size*2)
                if new_rect.colliderect(rocket_rect):
                    overlap = True
                    break

            if not overlap:
                obstacles.append(new_rect)
                break
    return obstacles