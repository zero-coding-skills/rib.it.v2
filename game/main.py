import os

import pygame
from init import Breakable, Moving, Normal, clock, frame_rate, screen
from level import blocks
from switch import switch

os.system('cls')

while switch(None):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            switch("off")

    screen.fill("#111f15")
    blocks.draw(screen)

    pygame.display.flip()
    dt = clock.tick(frame_rate) / 1000




pygame.quit()
