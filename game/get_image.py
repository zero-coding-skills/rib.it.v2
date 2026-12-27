import pygame

"""
This function should grab a spritesheet and cut it into smaller images.
"""

def get_image(spritesheet, width, height, row, count, scale, skip):
    count -= 1 #cause nobody starts counting with zero BRUH
    sheet = pygame.image.load(spritesheet).convert_alpha()
    if count < 1:
        return sheet.subsurface(pygame.Rect(width, row * height, width, height))
    else:
        frames = []
        for i in range(count):
            frame = sheet.subsurface(pygame.Rect((i + skip) * width, row * height, width, height))
            frames.append(pygame.transform.scale_by(frame, scale))
        return frames
