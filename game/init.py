import pygame
from game_assets import (
    font,
    img_block_breakable,
    img_block_moving,
    img_block_normal,
)
from settings import (
    block_break_time,
    block_gap,
    block_regen_time,
    frame_rate,
    fullscreen,
    res_x,
    res_y,
    scale,
)

pygame.init()

stfu = { # this is just for zed to stop giving me useless warnings of not using variables that are actually in use
    block_break_time,
    block_regen_time,
    block_gap,
    frame_rate,
}

"""
All the files and classes that won't be needed for quick access (or not at all) in the game will be initialized here.
"""

settings = [
    "res_x",
    "res_y",
    "scale",
    "frame_rate",
    "block_gap",
    "block_regen_time",
    "block_break_time"
]

def_res_x = 854
def_res_y = 480
def_block_width = 32
def_block_height = 16
def_block_gap = 64
def_block_regen_time = 5
def_block_break_time = 4
def_frame_rate = 60
def_scale = res_x / def_res_x

for value in settings:
    if globals()[value] == 0:
        if value == "res_x":
            def_scale = 1
        globals()[value] = globals()["def_" + value]

if fullscreen:
    res_x, res_y = pygame.display.get_desktop_sizes()[0]
    screen = pygame.display.set_mode((res_x, res_y), pygame.FULLSCREEN)
else:
    screen = pygame.display.set_mode((res_x, res_y))

clock = pygame.time.Clock()

map_x, map_y = (
    res_x,
    4000
)

default_font = pygame.font.Font(font, int(100 * scale))

class Moving(pygame.sprite.Sprite):

    def __init__(self, speed, x, y):
        self.image = pygame.image.load(img_block_moving)
        self.image = pygame.transform.scale_by(self.image, scale)
        self.rect = self.image.get_rect()
        self.speed = self.speed
        self.x = self.x
        self.y = self.y
        self.rect.x = self.x
        self.rect.y = self.y

class Normal(pygame.sprite.Sprite):

    def __init__(self, x, y):
        self.image = pygame.image.load(img_block_normal)
        self.image = pygame.transform.scale_by(self.image, scale)
        self.rect = self.image.get_rect()
        self.x = self.x
        self.y = self.y
        self.rect.x = self.x
        self.rect.y = self.y

class Breakable(pygame.sprite.Sprite):

    def __init__(self, x ,y):
        self.image = pygame.image.load(img_block_breakable) #zmenit potom, protoze obrazkem je spritesheet
        self.image = pygame.transform.scale_by(self.image, scale)
        self.rect = self.image.get_rect()
        self.x = self.x
        self.y = self.y
        self.rect.x = self.x
        self.rect.y = self.y

class Map(pygame.sprite.Sprite):
    def __init__(self, img, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load(img)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
