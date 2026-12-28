import pygame
from game_assets import font, img_frog, img_point, rect_16x16, rect_32x16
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
def_scale = res_x / def_res_x * 2

count_img_moving = 4
count_img_normal = 4
count_img_breakable = 1
count_img_point_def = 5
count_img_point_act = 9

for value in settings:
    if globals()[value] == 0:
        if value == "res_x":
            def_scale = 2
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
        super().__init__()
        self.image = pygame.image.load(rect_32x16)
        self.image = pygame.transform.scale_by(self.image, scale)
        self.rect = self.image.get_rect()
        self.image = image
        self.image = pygame.transform.scale_by(self.image, scale)
        self.speed = speed
        self.x = x
        self.y = y
        self.rect.x = self.x
        self.rect.y = self.y

class Normal(pygame.sprite.Sprite):

    def __init__(self, x, y, image):
        super().__init__()
        self.image = pygame.image.load(rect_32x16)
        self.image = pygame.transform.scale_by(self.image, scale)
        self.rect = self.image.get_rect()
        self.image = image
        self.image = pygame.transform.scale_by(self.image, scale)
        self.x = x
        self.y = y
        self.rect.x = self.x
        self.rect.y = self.y

class Breakable(pygame.sprite.Sprite):

    def __init__(self, x ,y):
        super().__init__()
        self.image = pygame.image.load(rect_32x16)
        self.image = pygame.transform.scale_by(self.image, scale)
        self.rect = self.image.get_rect()
        self.x = x
        self.y = y
        self.rect.x = self.x
        self.rect.y = self.y

from level import generate

blocks = generate()


class Map(pygame.sprite.Sprite):
    def __init__(self, img, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load(img)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

class Player(pygame.sprite.Sprite):

    def __init__(self, x: float, y: float):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load(rect_16x16)
        self.image = pygame.transform.scale_by(self.image, scale)
        self.rect = self.image.get_rect()
        self.animation = {
            "idle": get_image(img_frog, 16, 16, 2, 4, scale, 0),
            "charge": get_image(img_frog, 16, 16, 1, 4, scale, 0),
            "charge_side": get_image(img_frog, 16, 16, 0, 4, scale, 0),
            "jump": get_image(img_frog, 16, 16, 4, 4, scale, 0),
            "jump_side": get_image(img_frog, 16, 16, 3, 4, scale, 0),
        }
        self.angle = 90.0
        self.velocity = (0, 0)
        self.x = x
        self.y = y
        self.charge_speed = 4
        self.jump_strenght = 10
        self.charging = False
        self.falling = True
        self.pointer = pygame.image.load(rect_16x16)
        self.pointer_animation = {
            "idle": get_image(img_point, 16, 16, 1, 5, scale, 0),
            "charge": get_image(img_point, 16, 16, 0, 9, scale, 0),
        }
        self.dragging = False


        def charge(self):

            """
            Updates player jump force when holding space.
            When released, sets player velocity to force * jump_force
            """

            if self.charge and not self.falling:
                self.force = min(8, self.force + self.charge.speed * dt)
            else:
                if self.force != 0:
                    self.velocity = self.jump_strenght * self.force
                self.force = 0

        def move(self):

            """
            Updates the frog's position based on velocity and "falling" value.
            """

            if self.falling:
                self.velocity[1] += -gravity * dt

            self.x += self.velocity[0] * scale * dt
            self.y += self.velocity[1] * scale * dt
            self.collision()

        def drag(self):

            """
            If dragging, sets the position of the frog to that of user's mouse cursor.
            """

            if self.dragging:
                self.x = pygame.mouse.get_pos()[0] - self.rect.width / 2
                self.y = pygame.mouse.get_pos()[1] - self.rect.height / 2

        def collision(self):

            """
            Checks if frog is standing on something and changes the 'self.falling' bool based on that.
            """

            col_rect = pygame.Rect(
                (self.rect.x, self.rect.y), (self.rect.width, self.rect.height + 1)
            )

            if self.y == res_y - self.rect.height:
                self.is_falling = False
            else:
                self.is_falling = True

            for block in blocks.sprites():
                if col_rect.colliderect(block):
                    pass

        def state(self):

            """
            Function for changing the animation of the frog.
            """

            #if

        def rotate(self, pivot: tuple[int, int])-> tuple[pygame.Surface, pygame.Surface, pygame.Rect]:

            """
            Rotates the arrow above player.
            Also rotates the player image if facing right.
            """

            image = pygame.Surface(
                (self.pointer.get_width(), self.pointer.get_height() * 2), pygame.SRCALPHA
            )
            image.blit(self.pointer, (0, 0))
            image = pygame.transform.rotozoom(image, self.angle - 90, 1)
            rect = image.get_rect()
            rect.center = pivot
            return image, rect

        def update(self):
            if (
                self.rect.collidepoint(pygame.mouse.get_pos())
                and pygame.mouse.get_pressed()[0]
            ):
                self.dragging = True
            elif not pygame.mouse.get_pressed()[0]:
                self.dragging = False

            self.drag()

            if not self.falling:
                self.velocity[1] = 0
                pointer, rect_pointer = self.rotate(
                    (int(self.x + self.rect.width * 0.5), self.y - scale * 5)
                )
                screen.blit(pointer, rect_pointer)

            if not self.falling:
                self.charge()
                self.move()
