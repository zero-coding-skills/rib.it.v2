from init import def_block_height, def_block_width, scale, screen


def generate():
    count_x = screen.x / scale / def_block_width
    count_y = screen.y / scale / def_block_height
