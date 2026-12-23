run = True

def switch(value):
    global run
    """
        Kinda useless.
        Don't know why I even created a separate file for this.
        Just kills the program.
    """
    if value == "off":
        run = False
    return run
