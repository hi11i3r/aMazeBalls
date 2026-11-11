from tkinter import * # type: ignore
from tkinter import ttk
from typing import Self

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
MAZ_WID: int = 5
MAZ_HEIGHT: int = 5
MAZ_DRW_TIM: float = 4.0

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
        print(int((self.__x2 + self.__x1) / 2), int((self.__y2 + self.__y1) / 2))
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
        self.__break_entrance_and_exit()

    def __create_cells(self):
        colm = []
        rolm = []
        #celList = []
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
        #print(len(self.__cells[0]))
        if self.win:
            for col in range(0, self.num_cols):
                for row in range(0, self.num_rows):
                    #print(col, row)
                    self.__draw_cell(col, row)

    def __break_entrance_and_exit(self):
        if self.win:
            self.__cells[0][0].has_top_wall = False  # pyright: ignore[reportAttributeAccessIssue]
            self.__cells[self.num_cols - 1][self.num_rows - 1].has_bottom_wall = False # pyright: ignore[reportAttributeAccessIssue]
            self.__draw_cell(0, 0)
            self.__draw_cell(self.num_cols - 1, self.num_rows - 1)
            #print(self.__cells[0][0].has_top_wall, self.__cells[self.num_cols - 1][self.num_rows - 1].has_bottom_wall)
            self.__draw_maze_r(0, 0, "Down", [])
        else:
            self.__cells[0][0] = "no_top"
            self.__cells[self.num_cols - 1][self.num_rows - 1] = "no_top"

    def __draw_maze_r(self, col: int, row: int, dir: str, visited: list[tuple[int,int]]):
        if col < 0 or row < 0 or col >= self.num_cols or row >= self.num_rows:
            raise Exception("index out of range") 
        if (col, row) not in visited:
            visited.append((col, row))
        if col == self.num_cols - 1 and row == self.num_rows - 1:
            print("Found the exit!")
            return
        elDirs = []
        if col != 0:
            if (col - 1, row) not in visited:
                elDirs.append("left")
        if col != self.num_cols - 1:
            if (col + 1, row) not in visited:
                elDirs.append("right")
        if row != 0:
            if (col, row - 1) not in visited:    
                elDirs.append("up")
        if row != self.num_rows - 1:
            if (col, row + 1) not in visited:
                elDirs.append("down")
        if len(elDirs) != 0:
            print(f"Visited cells: {len(visited)}\nEligible Directions: {elDirs}")
        if elDirs == []:
            print("No options")
            currIdx = visited.index((col, row))
            if currIdx == 0:
                print("Back out the entrance!")
                return
            revCol, revRow = visited[currIdx - 1][0], visited[currIdx - 1][1]
            revDir = calc_move_dir(visited[currIdx], visited[currIdx - 1])
            print(f"Going back {revDir} to {revCol},{revRow}")
            self.__draw_maze_r(revCol, revRow, revDir, visited)
            return
        newDir = random.choice(elDirs)  
        print(f"Heading: {newDir}")
        match newDir:
            case "down":
                self.__cells[col][row].has_bottom_wall = False # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]
                self.__draw_cell(col, row)
                self.__cells[col][row + 1].has_top_wall = False # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]
                self.__draw_cell(col, row + 1)
                self.__cells[col][row].draw_move(self.__cells[col][row + 1], False) # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]
                self.__draw_maze_r(col, row + 1, newDir, visited)
                return
                
                
            case "up":
                self.__cells[col][row].has_top_wall = False # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]
                self.__draw_cell(col, row)
                self.__cells[col][row - 1].has_bottom_wall = False # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]
                self.__draw_cell(col, row - 1)
                self.__cells[col][row - 1].draw_move(self.__cells[col][row], False) # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]
                self.__draw_maze_r(col, row - 1, newDir, visited)
                return
                
                
            case "left":
                self.__cells[col][row].has_left_wall = False # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]
                self.__draw_cell(col, row)
                self.__cells[col - 1][row].has_right_wall = False # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]
                self.__draw_cell(col - 1, row)
                self.__cells[col][row].draw_move(self.__cells[col - 1][row], False) # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]
                self.__draw_maze_r(col - 1, row, newDir, visited)
                return
                
            case "right":
                self.__cells[col][row].has_right_wall = False # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]
                self.__draw_cell(col, row)
                self.__cells[col + 1][row].has_left_wall = False # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]
                self.__draw_cell(col + 1, row)
                self.__cells[col][row].draw_move(self.__cells[col + 1][row], False) # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]
                self.__draw_maze_r(col + 1, row, newDir, visited)                          
                return                     

    
    def __draw_cell(self, col: int, row: int):
        #ctrCell: tuple[float, float] = (self.cell_size_x / 2, self.cell_size_y / 2)
        frm = Point(int(col * self.cell_size_x + 2), int(row * self.cell_size_y + 2))
        too = Point(int((col + 1) * self.cell_size_x - 2), int((row + 1) * self.cell_size_y - 2))
        #self.__cells[col][row].rand_walls() # pyright: ignore[reportAttributeAccessIssue]
        self.__cells[col][row].draw(frm, too) # pyright: ignore[reportAttributeAccessIssue]
        
        self.__animate()

    def __animate(self):
        self.win.redraw() # pyright: ignore[reportOptionalMemberAccess]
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
if __name__ == "__main__":
    main()