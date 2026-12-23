import pygame

def get_image(spritesheet, position):
    rect = pygame.Rect(spritesheet)
    image = pygame.Surface(rect.size).convert()
    image.blit(spritesheet)
