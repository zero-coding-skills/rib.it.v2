import os

import pygame
from init import (
    Player,
    blocks,
    clock,
    dt,
    frame_rate,
    res_x,
    res_y,
    scale,
    screen,
)
from switch import switch

os.system('cls')

frog = Player(res_x / 2, res_y - 16 * scale)
players = pygame.sprite.Group(frog)

while switch(None):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            switch("off")

    keys = pygame.key.get_pressed()

    if keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]:
        frog.charging = True
    else:
        frog.charging = False
    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        frog.angle += 100 * dt
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        frog.angle -= 100 * dt

    screen.fill("#111f15")
    blocks.draw(screen)
    players.draw(screen)
    frog.update()

    pygame.display.flip()
    dt = clock.tick(frame_rate) / 1000




pygame.quit()
