run = True

def switch(value):

    """
        Kinda pointless function.
        Don't know why I even created a separate file for this, could've just write 'run = False' into the game loop.
        Just kills the program.
        You can now stop the game from any file, but I don't know why would I need that.
    """

    global run

    if value == "off":
        run = False
    return run
