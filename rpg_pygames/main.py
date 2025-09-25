from combat import combat
from enemy import Enemy
from player import Player
import pygame, sys
from map import draw_map

pygame.init()
screen = pygame.display.set_mode((640, 480))
clock = pygame.time.Clock()

player = Player(100, 300)
enemy = Enemy(400, 300)

while True:
    screen.fill((0, 0, 0))
    draw_map(screen)

    screen.blit(player.image, player.rect)
    screen.blit(enemy.image, enemy.rect)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.rect.x -= 5
    if keys[pygame.K_RIGHT]:
        player.rect.x += 5
    if keys[pygame.K_UP]:
        player.rect.y -= 5
    if keys[pygame.K_DOWN]:
        player.rect.y += 5

    # Se encostar no inimigo → inicia batalha
    if player.rect.colliderect(enemy.rect):
        combat(screen, player, enemy)
        # Sai do jogo após a batalha
        enemy.rect.topleft = (-100, -100)
        pygame.quit()
        sys.exit()

    pygame.display.flip()
    clock.tick(30)
