#classes.py

import random
import time

from settings import *
from tkinter import Canvas, Tk
from typing import Self

def calc_move_dir(frm: tuple[int, int], too: tuple[int, int], opo: bool=False) -> str:
    vert = frm[1] - too[1]
    horz = frm[0] - too[0]
    if opo == True:
        vert *= -1
        horz *= -1
    if vert > 0 :
        return "up"
    if vert < 0 :
        return "down"
    if horz < 0 :
        return "right"
    if horz > 0 :
        return "left"
    return ""

def calc_dir_move(frm: tuple[int, int], dir: str) -> tuple[int, int] | None:
    match dir:
        case "up":
            return (frm[0], frm[1] - 1)
        case "down":
            return (frm[0], frm[1] + 1)
        case "left":
            return (frm[0] - 1, frm[1])
        case "right":
            return (frm[0] + 1, frm[1])
    return None

class Window:

    def __init__(self, width: int, height: int, seed: str="aMazeBalls"):
        self.width = width
        self.height = height
        self.root = Tk()
        self.root.wm_title(seed)
        self.Canv = Canvas(self.root, width = self.width, height = self.height, bg=BG_COL)
        self.Canv.pack()
        self.isRunning: bool = False 
        self.root.protocol("WM_DELETE_WINDOW", self.close)

    def redraw(self) -> None:
        self.root.update_idletasks()
        self.root.update()

    def wait_for_close(self) -> None:
        self.isRunning = True
        while self.isRunning == True:
            self.redraw()

    def close(self):
        #print("Setting run variable ...")
        self.isRunning = False

class Point:

    def __init__(self, xc: int, yc: int):
        self.x = xc
        self.y = yc      

class Line:

    def __init__(self, frm: Point, too: Point):
        self.start = frm
        self.end = too

    def draw(self, canvas: Canvas, col: str):
        canvas.create_line(self.start.x, self.start.y, self.end.x, self.end.y, fill=col, width=LN_WID)



class Cell:

    def __init__(self, screen: Canvas):
        self.has_left_wall: bool = True
        self.has_right_wall: bool = True
        self.has_top_wall: bool = True
        self.has_bottom_wall: bool = True
        self.__x1 = -1.0       
        self.__x2 = -1.0 
        self.__y1 = -1.0
        self.__y2 = -1.0
        self.__win = screen
        self.visited = False
        #self.rand_walls()

    def rand_walls(self):
        #print("Randomising walls...")
        bro = [True, False]
        self.has_left_wall = random.choice(bro)
        self.has_right_wall = random.choice(bro)
        self.has_top_wall = random.choice(bro)
        self.has_bottom_wall = random.choice(bro)
        
    def draw(self, frm: Point, too: Point):
        #print("Drawing cell...")
        if frm.x < too.x:
            self.__x1 = frm.x
            self.__x2 = too.x
        else:
            self.__x1 = too.x
            self.__x2 = frm.x

        if frm.y < too.y:
            self.__y1 = frm.y
            self.__y2 = too.y
        else:
            self.__y1 = too.y
            self.__y2 = frm.y

        TOP_LEFT = Point(self.__x1, self.__y1)
        BOT_LEFT = Point(self.__x1, self.__y2)
        TOP_RIGHT = Point(self.__x2, self.__y1)
        BOT_RIGHT = Point(self.__x2, self.__y2)
        LEFT_WALL = Line(TOP_LEFT, BOT_LEFT)
        RIGHT_WALL = Line(TOP_RIGHT, BOT_RIGHT)
        TOP_WALL = Line(TOP_LEFT, TOP_RIGHT)
        BOT_WALL = Line(BOT_LEFT, BOT_RIGHT)
        
        if self.has_left_wall == True:
            LEFT_WALL.draw(self.__win, CEL_COL)
        else:
            LEFT_WALL.draw(self.__win, BG_COL) 
        if self.has_right_wall == True:
            RIGHT_WALL.draw(self.__win, CEL_COL)
        else:
            RIGHT_WALL.draw(self.__win, BG_COL) 
        if self.has_top_wall == True:
            TOP_WALL.draw(self.__win, CEL_COL)
        else:
            TOP_WALL.draw(self.__win, BG_COL) 
        if self.has_bottom_wall == True:
            BOT_WALL.draw(self.__win, CEL_COL)
        else:
            BOT_WALL.draw(self.__win, BG_COL) 

    def draw_move(self, to_cell: Self, undo: bool): 
        frm = Point(int((self.__x2 + self.__x1) / 2), int((self.__y2 + self.__y1) / 2))
        #print(int((self.__x2 + self.__x1) / 2), int((self.__y2 + self.__y1) / 2))
        too = Point(int((to_cell.__x2 + to_cell.__x1) / 2), int((to_cell.__y2 + to_cell.__y1) / 2))
        move = Line(frm, too)
        if undo == True:
            move.draw(self.__win, UNDO_COL)
        else:
            move.draw(self.__win, DO_COL)