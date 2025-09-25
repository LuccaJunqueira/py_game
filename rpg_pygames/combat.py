# combat.py
import pygame
import random
from map import draw_map

FONT = None

def draw_health_bar(screen, x, y, current_hp, max_hp):
    """Desenha a barra de vida do personagem."""
    BAR_WIDTH = 100
    BAR_HEIGHT = 10
    ratio = current_hp / max_hp
    pygame.draw.rect(screen, (255,0,0), (x, y, BAR_WIDTH, BAR_HEIGHT))   # fundo vermelho
    pygame.draw.rect(screen, (0,255,0), (x, y, BAR_WIDTH * ratio, BAR_HEIGHT))  # vida verde

def combat(screen, player, enemy):
    global FONT
    clock = pygame.time.Clock()
    running = True

    # Atributos de batalha
    player_hp = 50
    enemy_hp = 40
    max_player_hp = 50
    max_enemy_hp = 40
    turn = "player"  # controla de quem é a vez
    action_message = "Sua vez!"
    winner = None

    if FONT is None:
        FONT = pygame.font.SysFont("Arial", 20)

    while running:
        draw_map(screen)  # desenha o mapa por trás

        # Desenha sprites
        screen.blit(player.image, (100, 200))
        if enemy_hp > 0:  # só desenha o inimigo se estiver vivo
            screen.blit(enemy.image, (400, 200))

        # Barras de vida
        draw_health_bar(screen, 100, 180, player_hp, max_player_hp)
        draw_health_bar(screen, 400, 180, enemy_hp, max_enemy_hp)

        # Mensagem da batalha
        msg_surface = FONT.render(action_message, True, (255,255,255))
        screen.blit(msg_surface, (200, 50))

        # Botões de ação (só aparecem na vez do player)
        attack_btn = pygame.Rect(100, 400, 120, 40)
        defend_btn = pygame.Rect(250, 400, 120, 40)
        if turn == "player" and winner is None:
            pygame.draw.rect(screen, (0,0,255), attack_btn)
            pygame.draw.rect(screen, (0,0,255), defend_btn)
            screen.blit(FONT.render("Atacar", True, (255,255,255)), (attack_btn.x+20, attack_btn.y+10))
            screen.blit(FONT.render("Defender", True, (255,255,255)), (defend_btn.x+20, defend_btn.y+10))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN and turn == "player" and winner is None:
                if attack_btn.collidepoint(event.pos):
                    dmg = random.randint(5,10)
                    enemy_hp -= dmg
                    action_message = f"Você causou {dmg} de dano!"
                    turn = "enemy"
                elif defend_btn.collidepoint(event.pos):
                    action_message = "Você se defendeu!"
                    player_defending = True
                    turn = "enemy"

        # Turno do inimigo (com delay pra dar sensação de turno separado)
        if turn == "enemy" and winner is None:
            pygame.time.delay(1000)  # pausa de 1s antes do ataque
            choice = random.choice(["attack", "wait"])
            if choice == "attack" and enemy_hp > 0:
                dmg = random.randint(3,8)
                player_hp -= dmg
                action_message = f"Inimigo atacou e causou {dmg} de dano!"
            else:
                action_message = "Inimigo hesitou..."
            turn = "player"

        # Verificação de vitória
        if player_hp <= 0 and winner is None:
            winner = "enemy"
            action_message = "Você perdeu!"
        elif enemy_hp <= 0 and winner is None:
            winner = "player"
            action_message = "Você venceu!"

        # Se já tiver vencedor, só exibe mensagem e espera fechar
        if winner:
            pygame.display.flip()
            pygame.time.delay(2000)  # espera 2 segundos
            running = False

        clock.tick(30)
