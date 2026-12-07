import random
import pygame
from settings import fullscreen, max_x, max_y
from texture import img_block_moving, img_block_breakable, img_block_normal1, img_block_normal2

"""
All the files and classes that won't be needed for quick access in the game will be initialized here.
"""



class Moving(pygame.sprite.Sprite):

    def __init__(self):
        self.image = pygame.image.load(img_block_moving)

class Normal(pygame.sprite.Sprite):

    def __init__(self):
        self.variant = randint
        self.image = pygame.image.load()

class Breakable(pygame.sprite.Sprite):

    def __init__(self):
        self.image = pygame.image.load()

class Screen(pygame.sprite.Sprite):

    def __init__(self):
        self.x = max_x
        self.y = max_y
        self.fullscreen = fullscreen

class Map(pygame.sprite.Sprite):
    def __init__(self, img, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load(img)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
