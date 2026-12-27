"""
    These are the game settings.
    You can configure the values here.
    For default game values, set to 0.


default values are:
    scale: automatically adjusts based on resolution
    resolution: 854 x 480 pixels
    frame rate: 60FPS
    block_gap: 64
    block regen time: 5s
    block break time: 4s

"""
scale = 0  # scales the size of everything.
fullscreen = False
res_x, res_y = (0, 0) # set the game resolution (windowed mode)
frame_rate = 0
block_gap = 0  # the height gap between platforms
block_regen_time = 0  # the time (in seconds) it takes to regenerate breakable blocks
block_break_time = 0  # the time (in seconds) it takes to break a  block (it will be actually more time)
gravity = 0
