import pygame
import os

class Enemy:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.health = 50
        self.attack = 15
        
        # Caminho seguro para sprite
        current_path = os.path.dirname(__file__)
        sheet_path = os.path.join(current_path, "assets", "enemy_spritesheet.png")
        sheet = pygame.image.load(sheet_path).convert_alpha()

        sprite_width = 64
        sprite_height = 64
        self.image = sheet.subsurface(pygame.Rect(0, 0, sprite_width, sprite_height))

        self.rect = self.image.get_rect(topleft=(self.x, self.y))

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))
