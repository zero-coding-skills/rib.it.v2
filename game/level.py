import random

import pygame
from init import (
    Breakable,
    Moving,
    Normal,
    block_gap,
    def_block_height,
    def_block_width,
    map_y,
    res_x,
    res_y,
    scale,
)

count_x = res_x / scale / def_block_width
count_y = map_y / def_block_height
last_pos = random.randint(0, int(count_x))
blocks = pygame.sprite.Group()

def generate():
    global last_pos

    line = 0
    y = (-map_y + res_y) + line * (def_block_height + block_gap) * scale

    while y < count_y:
        x = random.randint(0, int(count_x))
        type = random.randint(1, 5)

        if last_pos + 4 <= x <= last_pos + 2 or last_pos + 4 >= x >= last_pos + 2:
            b = None
            if type == 1 or type == 3 or type == 5:
                b = Normal(x, y)
            elif type == 2:
                b = Moving(random.randint(1, 4), x ,y)
            elif type == 4:
                b = Breakable(x, y)
            else:
                print("how bro")

            last_pos = x
            line += 1
            blocks.add(b)
