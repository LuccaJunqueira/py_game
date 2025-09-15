import pygame
import os

def draw_map(screen):
    # Pega o caminho da pasta atual
    current_path = os.path.dirname(__file__)
    
    # Caminho do background
    bg_path = os.path.join(current_path, "assets", "background.png")
    
    # Carrega e desenha o background
    bg_image = pygame.image.load(bg_path).convert()
    screen.blit(bg_image, (0, 0))