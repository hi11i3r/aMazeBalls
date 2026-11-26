#main.py
import time
import random

from settings import *
from classes import Window
from maze import Maze

def main(*args):
    random.seed(time.time())
    win = Window(WIN_WID, WIN_HI)
    mazone = Maze(1, 2, MAZ_HEIGHT, MAZ_WID, WIN_WID / MAZ_WID, WIN_HI / MAZ_HEIGHT, win)
    
    win.wait_for_close()

if __name__ == "__main__":
    main()