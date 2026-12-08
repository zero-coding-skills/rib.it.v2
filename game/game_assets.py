import random

from file_location import file_location

"""
A place for all the textures the game needs.
"""

font = f"{file_location}assets/jersey10.ttf"
img_frog = f"{file_location}assets/frog16.png"
img_block_normal = f"{file_location}assets/block" + str(random.randint(0, 1)) + ".png"
img_block_moving = f"{file_location}assets/cloud.png"
img_block_breakable = f"{file_location}assets/breakblock.png"
