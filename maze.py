#Maze.py

import time
import random

from settings import MAZ_DRW_TIM
from classes import Cell, Window, Point, calc_move_dir

class Maze:

    def __init__(
      self,
      x1: int,
      y1: int,
      num_rows: int,
      num_cols: int,
      cell_size_x: float,
      cell_size_y: float,
      win: Window,
    ) -> None:
        self.x1 = x1
        self.y1 = y1
        self.num_rows = num_rows
        self.num_cols = num_cols
        self.cell_size_x = cell_size_x
        self.cell_size_y = cell_size_y
        self.win = win
        self.num_cells = self.num_rows * self.num_cols
        self.__cells: list[list[Cell]] = []
        self.visited: list[tuple[int,int]] = []
        self.__create_cells()
        self.__break_entrance_and_exit()

    def __create_cells(self):
        #colm = []
        for col in range(self.num_cols):
            rolm: list[Cell] = []
            for row in range(self.num_rows):
                rolm.append(Cell(self.win.Canv))
            self.__cells.append(rolm)
        for col in range(self.num_cols):
            for row in range(self.num_rows):
                self.__draw_cell(col, row)

    def __break_entrance_and_exit(self):
        self.__cells[0][0].has_top_wall = False  # pyright: ignore[reportAttributeAccessIssue]
        self.__cells[self.num_cols - 1][self.num_rows - 1].has_bottom_wall = False # pyright: ignore[reportAttributeAccessIssue]
        self.__draw_cell(0, 0)
        self.__draw_cell(self.num_cols - 1, self.num_rows - 1)
        self.say_walls()
        self.__draw_maze_r(0, 0)

    def __get_walls(self, visited: list[tuple[int,int]]) -> list[tuple[bool,bool,bool,bool]]:
        retList = []
        if not visited or len(visited) == 0:
            return retList
        for i in range(len(visited)):
            tupTl = (
                self.__cells[visited[i][0]][visited[i][1]].has_top_wall,
                self.__cells[visited[i][0]][visited[i][1]].has_left_wall,
                self.__cells[visited[i][0]][visited[i][1]].has_right_wall,
                self.__cells[visited[i][0]][visited[i][1]].has_bottom_wall
            )
            retList.append(tupTl)
        return retList

    def reset_visited(self) -> None:
        self.visited = []
    
    def say_walls(self) -> None:
        wallLst = self.__get_walls(self.visited)
        if self.visited == []:
            print(self.__cells[0][0].has_top_wall, self.__cells[0][0].has_bottom_wall)
            print(self.__cells[0][1].has_top_wall, self.__cells[0][1].has_bottom_wall)
            print(self.__cells[1][0].has_top_wall, self.__cells[1][0].has_bottom_wall)
            return
        for cell in range(len(self.visited)):
            print(self.visited[cell], wallLst[cell])
    
    def __draw_maze_r(self, col: int, row: int):
        if col < 0 or row < 0 or col >= self.num_cols or row >= self.num_rows:
            raise Exception("index out of range") 
        if (col, row) not in self.visited:
            self.visited.append((col, row))
        if col == self.num_cols - 1 and row == self.num_rows - 1:
            print("Found the exit!")
            print(f"Visited {len(self.visited)} cells.")
            self.say_walls()
            return
        elDirs = []
        if col != 0:
            if (col - 1, row) not in self.visited:
                elDirs.append("left")
        if col != self.num_cols - 1:
            if (col + 1, row) not in self.visited:
                elDirs.append("right")
        if row != 0:
            if (col, row - 1) not in self.visited:    
                elDirs.append("up")
        if row != self.num_rows - 1:
            if (col, row + 1) not in self.visited:
                elDirs.append("down")
        if len(elDirs) != 0:
            print(f"Visited cells: {len(self.visited)}\nEligible Directions: {elDirs}")
        if elDirs == []:
            print("No options")
            currIdx = self.visited.index((col, row))
            if currIdx == 0:
                print("Back out the entrance!")
                return
            revCol, revRow = self.visited[currIdx - 1][0], self.visited[currIdx - 1][1]
            revDir = calc_move_dir(self.visited[currIdx], self.visited[currIdx - 1])
            print(f"Going back {revDir} to {revCol},{revRow}")
            self.__draw_maze_r(revCol, revRow)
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
                self.__draw_maze_r(col, row + 1)
                return
                
                
            case "up":
                self.__cells[col][row].has_top_wall = False # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]
                self.__draw_cell(col, row)
                self.__cells[col][row - 1].has_bottom_wall = False # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]
                self.__draw_cell(col, row - 1)
                self.__cells[col][row - 1].draw_move(self.__cells[col][row], False) # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]
                self.__draw_maze_r(col, row - 1)
                return
                
                
            case "left":
                self.__cells[col][row].has_left_wall = False # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]
                self.__draw_cell(col, row)
                self.__cells[col - 1][row].has_right_wall = False # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]
                self.__draw_cell(col - 1, row)
                self.__cells[col][row].draw_move(self.__cells[col - 1][row], False) # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]
                self.__draw_maze_r(col - 1, row)
                return
                
            case "right":
                self.__cells[col][row].has_right_wall = False # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]
                self.__draw_cell(col, row)
                self.__cells[col + 1][row].has_left_wall = False # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]
                self.__draw_cell(col + 1, row)
                self.__cells[col][row].draw_move(self.__cells[col + 1][row], False) # pyright: ignore[reportArgumentType, reportAttributeAccessIssue]
                self.__draw_maze_r(col + 1, row)                          
                return                     

    
    def __draw_cell(self, col: int, row: int):
        #ctrCell: tuple[float, float] = (self.cell_size_x / 2, self.cell_size_y / 2)
        frm = Point(int(col * self.cell_size_x + 2), int(row * self.cell_size_y + 2))
        too = Point(int((col + 1) * self.cell_size_x - 2), int((row + 1) * self.cell_size_y - 2))
        self.__cells[col][row].draw(frm, too) # pyright: ignore[reportAttributeAccessIssue]
        
        self.__animate()

    def __animate(self):
        self.win.redraw() # pyright: ignore[reportOptionalMemberAccess]
        time.sleep(MAZ_DRW_TIM / self.num_cells)    
