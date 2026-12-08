import pygame
from settings import fullscreen, max_x, max_y, scale
from texture import (
    font,
    img_block_breakable,
    img_block_moving,
    img_block_normal,
)

"""
All the files and classes that won't be needed for quick access in the game will be initialized here.
"""

settings = []

def_res_x = 854
def_res_y = 480
def_block_width = 32
def_block_height = 16
def_block_gap = 64
def_block_regen_time = 5
def_break_time = 4
def_frame_rate = 60

for x in settings:
    pass


map_x, map_y = (
    max_x,
    4000
)



if scale == 0:
    if fullscreen:
        max_x, max_y = pygame.display.get_desktop_sizes()[0]
    scale = max_x/ def_res_x

file_location = "game/"
try:
    default_font = pygame.font.Font(font, int(100 * scale))
except OSError:
    file_location = ""
    default_font = pygame.font.Font(font, int(100 * scale))

class Moving(pygame.sprite.Sprite):

    def __init__(self, speed, x, y):
        self.image = pygame.image.load(img_block_moving)
        self.image = pygame.transform.scale_by(self.image, scale)
        self.rect = self.image.get_rect()
        self.speed = self.speed
        self.x = self.x
        self.y = self.y

class Normal(pygame.sprite.Sprite):

    def __init__(self):
        self.image = pygame.image.load(img_block_normal)
        self.image = pygame.transform.scale_by(self.image, scale)
        self.rect = self.image.get_rect()

class Breakable(pygame.sprite.Sprite):

    def __init__(self):
        self.image = pygame.image.load(img_block_breakable) #zmenit potom, protoze obrazkem je spritesheet
        self.image = pygame.transform.scale_by(self.image, scale)
        self.rect = self.image.get_rect()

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


screen = Screen()
