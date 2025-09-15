import pygame
import random

def combat(screen, player, enemy):
    font = pygame.font.SysFont(None, 30)
    clock = pygame.time.Clock()
    turn = "player"
    combat_over = False

    while not combat_over:
        screen.fill((200, 200, 200))  # Fundo da batalha

        # Barras de vida
        pygame.draw.rect(screen, (255,0,0), (50, 50, player.health * 2, 30))
        pygame.draw.rect(screen, (0,0,255), (350, 50, enemy.health * 2, 30))
        text_player = font.render(f"Jogador: {player.health} HP", True, (0,0,0))
        text_enemy = font.render(f"Inimigo: {enemy.health} HP", True, (0,0,0))
        screen.blit(text_player, (50, 20))
        screen.blit(text_enemy, (350, 20))

        # Mensagem de turno
        if turn == "player":
            msg = "Sua vez! Pressione 'A' para atacar"
        else:
            msg = "Turno do inimigo..."
        text_msg = font.render(msg, True, (0, 128, 0))
        screen.blit(text_msg, (50, 100))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN and turn == "player":
                if event.key == pygame.K_a:
                    damage = random.randint(10, player.attack)
                    enemy.health -= damage
                    turn = "enemy"

        if turn == "enemy":
            pygame.time.delay(500)
            damage = random.randint(5, enemy.attack)
            player.health -= damage
            turn = "player"

        if player.health <= 0 or enemy.health <= 0:
            combat_over = True

        clock.tick(30)

    # Retorna True se jogador venceu, False se perdeu
    return player.health > 0
