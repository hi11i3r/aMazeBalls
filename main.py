#main.py

import random
import sys

from settings import *
from classes import Window
from maze import Maze

def main(*args):
    seed = sys.argv[1] if len(sys.argv) > 1 else TITLE
    random.seed(seed)
    win = Window(WIN_WID, WIN_HI, seed)
    mazone = Maze(MAZ_HEIGHT, MAZ_WID, WIN_WID / MAZ_WID, WIN_HI / MAZ_HEIGHT, win)
    print(f"Seed: {win.root.wm_title()}")
    mazone.solve()
    win.wait_for_close()

if __name__ == "__main__":
    main()