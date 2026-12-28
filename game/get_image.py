import pygame


def get_image(spritesheet, width, height, row, count, scale, skip):

    """
    Loads images from spritesheets.
    """

    count -= 1 #cause nobody starts counting with zero BRUH
    sheet = pygame.image.load(spritesheet).convert_alpha()
    if count < 0:
        print("Counting starts with 1, thanks.")
        return None
    elif count < 1:
        return pygame.transform.scale_by(sheet.subsurface(pygame.Rect(width, row * height, width, height)), scale)
    else:
        frames = []
        for i in range(count):
            frame = sheet.subsurface(pygame.Rect((i + skip) * width, row * height, width, height))
            frames.append(pygame.transform.scale_by(frame, scale))
        return frames
