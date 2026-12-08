import pygame

pygame.init()

file_location = "game/"
font = f"{file_location}assets/jersey10.ttf"

try:
    default_font = pygame.font.Font(font, 1)
except ImportError:
    file_location = ""
