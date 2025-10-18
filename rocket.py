import pygame
import math
from config import *
from bullet import Bullet

class Rocket:
    def __init__(self, x, y, color, controls):
        self.x = x
        self.y = y
        self.angle = 0
        self.speed = 0
        self.color = color
        self.controls = controls
        self.size = 20
        self.health = 3
        self.score = 0
        self.trail = []
        self.velocity_x = 0
        self.velocity_y = 0
        self.acceleration = 0.2
        self.friction = 0.05
        self.max_speed = 6
        self.turn_speed = 3
        self.big_bullet = False

    def update(self, keys, obstacles):
        # --- Поворот ---
        if keys[self.controls['left']]:
            self.angle -= self.turn_speed
        if keys[self.controls['right']]:
            self.angle += self.turn_speed

        # --- Управление ускорением ---
        if keys[self.controls['up']]:
            self.velocity_x += math.cos(math.radians(self.angle)) * self.acceleration
            self.velocity_y += math.sin(math.radians(self.angle)) * self.acceleration

        # --- Торможение (трение) ---
        self.velocity_x *= (1 - self.friction)
        self.velocity_y *= (1 - self.friction)

        # --- Ограничение скорости ---
        speed = (self.velocity_x**2 + self.velocity_y**2)**0.5
        if speed > self.max_speed:
            scale = self.max_speed / speed
            self.velocity_x *= scale
            self.velocity_y *= scale

        # --- Рассчитываем новое положение с учетом скорости ---
        new_x = self.x + self.velocity_x
        new_y = self.y + self.velocity_y

        # --- Проверка столкновения с препятствиями ---
        collision = False
        for obs in obstacles:
            if obs.collidepoint(new_x, new_y):
                collision = True
                break

        # --- Если нет столкновения, применяем движение ---
        if not collision:
            self.x = new_x
            self.y = new_y
        else:
            # Если столкновение, обнуляем скорость по направлению препятствия
            self.velocity_x = 0
            self.velocity_y = 0

        # --- Добавляем позицию в след ---
        self.trail.append((self.x, self.y))
        if len(self.trail) > 15:
            self.trail.pop(0)

        # --- Ограничение по экрану ---
        self.x %= WIDTH
        self.y %= HEIGHT


    def draw(self, screen, rocket_img):
        # --- Рисуем след ---
        for i, pos in enumerate(self.trail):
            alpha = int(255 * (i / len(self.trail)))
            s = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
            s.fill((*self.color, alpha))
            screen.blit(s, (pos[0]-self.size/2, pos[1]-self.size/2))

        # --- Рисуем саму ракету с вращением ---
        rotated = pygame.transform.rotate(rocket_img, -self.angle - 45)
        rect = rotated.get_rect(center=(self.x, self.y))
        screen.blit(rotated, rect)

        # --- Рисуем огонь из двигателя, если ракета движется ---
        speed = (self.velocity_x**2 + self.velocity_y**2)**0.5
        if speed > 0.5:  # минимальная скорость, чтобы огонь был виден
            # координаты задней части ракеты
            tip_x = self.x - math.cos(math.radians(self.angle)) * self.size
            tip_y = self.y - math.sin(math.radians(self.angle)) * self.size
            pygame.draw.circle(screen, (255, 100, 0), (int(tip_x), int(tip_y)), 5)
    
    def shoot(self):
        # Создаём пулю спереди ракеты
        tip_x = self.x + math.cos(math.radians(self.angle)) * self.size
        tip_y = self.y + math.sin(math.radians(self.angle)) * self.size
        big = self.big_bullet if hasattr(self, 'big_bullet') else False
        return Bullet(tip_x, tip_y, self.angle, self.color, big=big)
    def check_collision(self, bullet):
        # Считаем расстояние между пулей и центром ракеты
        dx = self.x - bullet.x
        dy = self.y - bullet.y
        distance = (dx**2 + dy**2)**0.5
        if distance < self.size:
            return True
        return False
