import pygame
from game.game import blocks
from game_assets import font, img_block, img_frog, img_point
from get_image import get_image
from settings import (
    block_break_time,
    block_gap,
    block_regen_time,
    frame_rate,
    fullscreen,
    gravity,
    res_x,
    res_y,
    scale,
)

pygame.init()

stfu_editor = { # this is just for zed to stop giving me useless warnings of not using variables that are actually in use
    block_break_time,
    block_regen_time,
    block_gap,
    gravity,
    blocks,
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
    "block_break_time",
    "gravity",
]

def_res_x = 854
def_res_y = 480
def_block_width = 32
def_block_height = 16
def_block_gap = 64
def_block_regen_time = 5
def_block_break_time = 4
def_frame_rate = 60
def_gravity = 10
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
dt = clock.tick(frame_rate) / 1000

map_x, map_y = (
    res_x,
    4000
)

default_font = pygame.font.Font(font, int(100 * scale))

class Moving(pygame.sprite.Sprite):

    def __init__(self, speed, x, y, image):
        self.image = pygame.image.load(image)
        self.image = pygame.transform.scale_by(self.image, scale)
        self.rect = self.image.get_rect()
        self.speed = self.speed
        self.x = self.x
        self.y = self.y
        self.rect.x = self.x
        self.rect.y = self.y

class Normal(pygame.sprite.Sprite):

    def __init__(self, x, y, image):
        self.image = pygame.image.load(image)
        self.image = pygame.transform.scale_by(self.image, scale)
        self.rect = self.image.get_rect()
        self.x = self.x
        self.y = self.y
        self.rect.x = self.x
        self.rect.y = self.y

class Breakable(pygame.sprite.Sprite):

    def __init__(self, x ,y):
        self.image = pygame.image.load(get_image(img_block, 32, 16, 2, 1, scale)) #zmenit potom, protoze obrazkem je spritesheet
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

class Player(pygame.sprite.Sprite):

    def __init__(self, x: float, y: float, charge: float):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load(get_image(img_frog, 16, 16, 2, 1, scale, 0))
        self.rect = self.image.get_rect()
        self.animation = {
            "idle": get_image(img_frog, 16, 16, 2, 4, scale, 0),
            "charge": get_image(img_frog, 16, 16, 1, 4, scale, 0),
            "charge_side": get_image(img_frog, 16, 16, 0, 4, scale, 0),
            "jump": get_image(img_frog, 16, 16, 4, 4, scale, 0),
            "jump_side": get_image(img_frog, 16, 16, 3, 4, scale, 0),
        }
        self.angle = 90
        self.velocity = (0, 0)
        self.x = x
        self.y = y
        self.charge_speed = 4
        self.jump_strenght = 10
        self.charge = False
        self.falling = True
        self.pointer = pygame.image.load(get_image(img_point, 16, 16, 0, 1, scale, 0))
        self.pointer_animation = {
            "idle": get_image(img_point, 16, 16, 1, 5, scale, 0),
            "charge": get_image(img_point, 16, 16, 0, 9, scale, 0),
        }
        self.dragging = False


        def charging(self):
            """
            Updates player jump force when holding space.
            When released, sets player velocity to force * 10
            """
            if self.charge and not self.falling:
                self.force = min(8, self.force + self.charge.speed * dt)
            else:
                if self.force != 0:
                    self.velocity = self.jump_strenght * self.force
                self.force = 0

        def move(self):
            if self.falling:
                self.velocity[1] += -gravity * dt

            self.x += self.velocity[0] * scale * dt
            self.y += self.velocity[1] * scale * dt
            self.collision()

        def drag(self):
            if self.dragging:
                self.x = pygame.mouse.get_pos()[0] - self.rect.width / 2
                self.y = pygame.mouse.get_pos()[1] - self.rect.height / 2

        def collision(self):


            col_rect = pygame.Rect(
                (self.rect.x, self.rect.y), (self.rect.width, self.rect.height + 1)
            )
            for block in blocks.sprites():
                if col_rect.colliderect(block):
                    #if
                    pass

        def state(self):

            """
            Function for changing the animation of the frog.
            """

            #if
