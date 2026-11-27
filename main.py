#main.py

import random

from settings import *
from classes import Window
from maze import Maze

def main(*args):
    random.seed()
    win = Window(WIN_WID, WIN_HI)
    mazone = Maze(MAZ_HEIGHT, MAZ_WID, WIN_WID / MAZ_WID, WIN_HI / MAZ_HEIGHT, win)
    
    win.wait_for_close()

if __name__ == "__main__":
    main()