import pygame
import os

class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.health = 100
        self.attack = 20
        self.speed = 5

        # Caminho seguro para o sprite
        current_path = os.path.dirname(__file__)
        sheet_path = os.path.join(current_path, "assets", "player_spritesheet.png")
        sheet = pygame.image.load(sheet_path).convert_alpha()

        # Pega o primeiro sprite (esquerda)
        sprite_width = 64
        sprite_height = 64
        self.image = sheet.subsurface(pygame.Rect(0, 0, sprite_width, sprite_height))

        self.rect = self.image.get_rect(topleft=(self.x, self.y))

    def move(self, keys, width, height):
        if keys[pygame.K_LEFT]:
            self.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.x += self.speed
        if keys[pygame.K_UP]:
            self.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.y += self.speed

        # Limites da tela
        self.x = max(0, min(width - self.rect.width, self.x))
        self.y = max(0, min(height - self.rect.height, self.y))
        self.rect.topleft = (self.x, self.y)

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))

