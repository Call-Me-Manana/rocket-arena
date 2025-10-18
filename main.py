import pygame
from config import *
from rocket import Rocket
from obstacle import generate_obstacles
from effects import Explosion
from powerups import PowerUp

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rocket Arena")

clock = pygame.time.Clock()
running = True

# --- Создание игроков ---
player1 = Rocket(200, 300, RED, {
    'up': pygame.K_w,
    'left': pygame.K_a,
    'right': pygame.K_d,
})
player2 = Rocket(600, 300, BLUE, {
    'up': pygame.K_UP,
    'left': pygame.K_LEFT,
    'right': pygame.K_RIGHT,
})

players = [player1, player2]
bullets = []

shoot_cooldown_p1 = False
shoot_cooldown_p2 = False

# создаём начальные препятствия
obstacles = generate_obstacles(num_blocks=5, rockets=players)

explosions = []

rocket_img = pygame.image.load("rocket.webp").convert_alpha()
rocket_img = pygame.transform.scale(rocket_img, (40, 40))

powerups = [PowerUp() for _ in range(3)]  # три бонуса на арене

def apply_powerup(player, type):
    if type == 'health':
        player.health = min(player.health + 1, 3)
    elif type == 'speed':
        player.max_speed += 3
        # вернем скорость к норме через 5 секунд
        pygame.time.set_timer(pygame.USEREVENT + 1, 5000)
        player.speed_boost = True
    elif type == 'bigbullet':
        player.big_bullet = True
        pygame.time.set_timer(pygame.USEREVENT + 2, 5000)
    elif type == 'shield':
        player.shield = True
        pygame.time.set_timer(pygame.USEREVENT + 3, 5000)

while running:
    

    keys = pygame.key.get_pressed()
    # --- Обработка выстрелов ---
    # --- Красная ракета ---
    if keys[pygame.K_SPACE]:
        if not shoot_cooldown_p1:
            red_bullets = [b for b in bullets if b.color == player1.color]
            if len(red_bullets) < 3:
                bullets.append(player1.shoot())
            shoot_cooldown_p1 = True
    else:
        shoot_cooldown_p1 = False  # кнопка отпущена → можно стрелять снова
    for obs in obstacles:
        pygame.draw.rect(screen, (100, 100, 100), obs)
    # --- Синяя ракета ---
    if keys[pygame.K_LCTRL]:
        if not shoot_cooldown_p2:
            blue_bullets = [b for b in bullets if b.color == player2.color]
            if len(blue_bullets) < 3:
                bullets.append(player2.shoot())
            shoot_cooldown_p2 = True
    else:
        shoot_cooldown_p2 = False
    # Обновление состояния
    for p in players:
        p.update(keys, obstacles)

    # Отрисовка
    screen.fill(BLACK)
    for obs in obstacles:
        pygame.draw.rect(screen, (100, 100, 100), obs)

    for p in players:
        p.draw(screen, rocket_img)

    for bullet in bullets[:]:  # копия списка для безопасного удаления
        bullet.update()
        bullet.draw(screen)
        if not bullet.alive:
            bullets.remove(bullet)
            continue
        for obs in obstacles:
            if obs.collidepoint(bullet.x, bullet.y):
                bullets.remove(bullet)
                break
        # Проверка попадания по игрокам
        for player in players:
            # пуля не уничтожает своего владельца
            if bullet.color != player.color:
                if player.check_collision(bullet):
                    player.health -= 1
                    # создаём эффект взрыва
                    explosions.append(Explosion(player.x, player.y, player.color))
                    bullets.remove(bullet)
                    # если здоровье = 0 → сброс позиции
                    if player.health <= 0:
                        # даём очко противнику
                        for p in players:
                            if p.color != player.color:
                                p.score += 1

                        # восстановление здоровья и сброс позиции
                        player.health = 3
                        if player.color == RED:
                            player.x, player.y = 200, 300
                        else:
                            player.x, player.y = 600, 300
                        # генерируем новые препятствия
                        obstacles = generate_obstacles(num_blocks=5, rockets=players)
    for e in explosions[:]:
        e.update()
        e.draw(screen)
        if not e.is_alive():
            explosions.remove(e)
    # --- Столкновение с бонусом ---
    for pu in powerups[:]:
        for player in players:
            player_rect = pygame.Rect(player.x - player.size, player.y - player.size,
                                    player.size*2, player.size*2)
            pu_rect = pygame.Rect(pu.x - pu.radius, pu.y - pu.radius, pu.radius*2, pu.radius*2)
            if player_rect.colliderect(pu_rect):
                apply_powerup(player, pu.type)
                powerups.remove(pu)
    # --- Обработка таймеров бонусов ---
    for event in pygame.event.get():
        if event.type == pygame.USEREVENT + 1:
            for p in players:
                p.max_speed = 6
                p.speed_boost = False
        if event.type == pygame.USEREVENT + 2:
            for p in players:
                p.big_bullet = False
        if event.type == pygame.USEREVENT + 3:
            for p in players:
                p.shield = False
        if event.type == pygame.QUIT:
            running = False
    # --- Отрисовка бонусов ---
    for pu in powerups:
        pu.draw(screen)
    # --- Отрисовка здоровья ---
    font = pygame.font.SysFont(None, 30)
    for idx, player in enumerate(players):
        # здоровье
        text_health = font.render(f"Health: {player.health}", True, WHITE)
        if player.color == RED:
            screen.blit(text_health, (10, 10))
        else:
            screen.blit(text_health, (WIDTH - 110, 10))

        # очки
        text_score = font.render(f"Score: {player.score}", True, WHITE)
        if player.color == RED:
            screen.blit(text_score, (10, 40))
        else:
            screen.blit(text_score, (WIDTH - 110, 40))

    # Обновление экрана
    pygame.display.flip()
    clock.tick(FPS)



pygame.quit()