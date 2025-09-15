import pygame
from player import Player
from enemy import Enemy
from map import draw_map
from combat import combat

pygame.init()

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 400
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("RPG Pygame")

clock = pygame.time.Clock()

# Cria player e inimigos
player = Player(100, 300)
enemies = [Enemy(400, 100), Enemy(500, 250)]

running = True
while running:
    draw_map(screen)

    keys = pygame.key.get_pressed()
    player.move(keys, SCREEN_WIDTH, SCREEN_HEIGHT)
    player.draw(screen)

    for enemy in enemies:
        enemy.draw(screen)

    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Checa colisão para iniciar combate
    for enemy in enemies:
        if player.rect.colliderect(enemy.rect):
            result = combat(screen, player, enemy)
            if result:
                enemies.remove(enemy)
            else:
                running = False
            break

    clock.tick(30)

pygame.quit()
