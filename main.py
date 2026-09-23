from tkinter import * # type: ignore
from tkinter import ttk

import time
import random

random.seed(time.time())

TITLE: str = "aMazeBalls"
BG_COL: str = "gray11"
LN_WID: int = 5
LN_COL: str = "cornflower blue"
CEL_COL: str = "orange"
UNDO_COL: str = "gray"
DO_COL: str = "lime green"
WIN_WID: int = 800
WIN_HI: int = 600
MAZ_WID: int = 10
MAZ_HEIGHT: int = 10
MAZ_DRW_TIM: float = 1.0

class Window:

    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height
        self.root = Tk()
        self.root.wm_title(TITLE)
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
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.__x1 = -1.0       
        self.__x2 = -1.0 
        self.__y1 = -1.0
        self.__y2 = -1.0
        self.__win = screen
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

        TOP_LEFT = Point(self.__x1, self.__y2)
        BOT_LEFT = Point(self.__x1, self.__y1)
        TOP_RIGHT = Point(self.__x2, self.__y2)
        BOT_RIGHT = Point(self.__x2, self.__y1)
        LEFT_WALL = Line(TOP_LEFT, BOT_LEFT)
        RIGHT_WALL = Line(TOP_RIGHT, BOT_RIGHT)
        TOP_WALL = Line(TOP_LEFT, TOP_RIGHT)
        BOT_WALL = Line(BOT_LEFT, BOT_RIGHT)
        
        if self.has_left_wall:
            LEFT_WALL.draw(self.__win, CEL_COL)
        if self.has_right_wall:
            RIGHT_WALL.draw(self.__win, CEL_COL)
        if self.has_top_wall:
            TOP_WALL.draw(self.__win, CEL_COL)
        if self.has_bottom_wall:
            BOT_WALL.draw(self.__win, CEL_COL)

    def draw_move(self, to_cell, undo: bool): # type: ignore
        frm = Point(int((self.__x2 + self.__x1) / 2), int((self.__y2 + self.__y1) / 2))
        too = Point(int((to_cell.__x2 + to_cell.__x1) / 2), int((to_cell.__y2 + to_cell.__y1) / 2))
        move = Line(frm, too)
        if undo == True:
            move.draw(self.__win, UNDO_COL)
        else:
            move.draw(self.__win, DO_COL)
        
class Maze:

    def __init__(
      self,
      x1: int,
      y1: int,
      num_rows: int,
      num_cols: int,
      cell_size_x: float,
      cell_size_y: float,
      win: Window | None,
   ) -> None:
        self.x1 = x1
        self.y1 = y1
        self.num_rows = num_rows
        self.num_cols = num_cols
        self.cell_size_x = cell_size_x
        self.cell_size_y = cell_size_y
        self.win = win
        self.num_cells = self.num_rows * self.num_cols
        self.__cells: list[list[Cell | str]] = []
        self.__create_cells()

    def __create_cells(self):
        colm = []
        rolm = []
        celList = []
        #for i in range(self.num_cells):
        #    celList.append(Cell(self.win.Canv))
        #print(len(celList))
        #celListi = 0
        for col in range(self.num_cols):
            for row in range(self.num_rows):
                if not self.win:
                    rolm.append("Cell")
                else:
                    rolm.append(Cell(self.win.Canv))
                #print(f"{celListi}", end="\r")
                #celListi += 1
            colm.append(rolm)
        self.__cells = colm
        print(len(self.__cells[0]))
        if self.win:
            for col in range(0, self.num_cols):
                for row in range(0, self.num_rows):
                    #print(col, row)
                    self.__draw_cell(col, row)

    def __draw_cell(self, col: int, row: int):
        #ctrCell: tuple[float, float] = (self.cell_size_x / 2, self.cell_size_y / 2)
        frm = Point(int(col * self.cell_size_x + 2), int(row * self.cell_size_y + 2))
        too = Point(int((col + 1) * self.cell_size_x - 2), int((row + 1) * self.cell_size_y - 2))
        self.__cells[col][row].rand_walls()
        self.__cells[col][row].draw(frm, too)
        self.__animate()

    def __animate(self):
        self.win.redraw()
        time.sleep(MAZ_DRW_TIM / self.num_cells)    

def main(*args):
    win = Window(WIN_WID, WIN_HI)
    mazone = Maze(1, 2, MAZ_HEIGHT, MAZ_WID, WIN_WID / MAZ_WID, WIN_HI / MAZ_HEIGHT, win)
    win.wait_for_close()
"""
    pntList: list[Point] = []
    celList: list[Cell] = []

    for i in range(0, 23):
        pntList.append(Point(1,1))
        pntList.append(Point(random.randint(1, 800), random.randint(1, 600)))
        #print(f"{poi.x} {poi.y}")
    
    for j in range(0, len(pntList) - 2):
        celList.append(Cell(win.Canv))
        celList[j].rand_walls()
        #print(len(celList), random.choice([True, False]))

    for l in range(0, len(celList) - 2):
        celList[l].draw(pntList[l], pntList[l + 1])

    for k in range(0, len(celList) - 2):
        celList[k].draw_move(celList[k + 1], random.choice([True, False]))
        #line  = Line(pntList[j], pntList[j + 1])
        #line.draw(win.Canv, LN_COL)
"""

"""
    try:
        value = float(feet.get())
        meters.set(round(0.3048 * value, 4))
    except ValueError:
        pass
root = Tk()
root.title("Feet to Meters")

mainframe = ttk.Frame(root, padding=(3, 3, 12, 12))
mainframe.grid(column=0, row=0, sticky=(N, W, E, S))

feet = StringVar()
feet_entry = ttk.Entry(mainframe, width=7, textvariable=feet)
feet_entry.grid(column=2, row=1, sticky=(W, E))

meters = StringVar()
ttk.Label(mainframe, textvariable=meters).grid(column=2, row=2, sticky=(W, E))

ttk.Button(mainframe, text="Calculate", command=main).grid(column=3, row=3, sticky=W)

ttk.Label(mainframe, text="feet").grid(column=3, row=1, sticky=W)
ttk.Label(mainframe, text="is equivalent to").grid(column=1, row=2, sticky=E)
ttk.Label(mainframe, text="meters").grid(column=3, row=2, sticky=W)

root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)
mainframe.columnconfigure(2, weight=1)
for child in mainframe.winfo_children(): 
    child.grid_configure(padx=5, pady=5)

feet_entry.focus()
root.bind("<Return>", main)

root.mainloop()

"""

if __name__ == "__main__":
    main()