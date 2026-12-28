#Maze.py

import time
import random

from settings import MAZ_DRW_TIM
from classes import Cell, Window, Point, calc_move_dir, calc_dir_move

class Maze:

    def __init__(
      self,
      num_rows: int,
      num_cols: int,
      cell_size_x: float,
      cell_size_y: float,
      win: Window,
    ) -> None:
        self.num_rows = num_rows
        self.num_cols = num_cols
        self.cell_size_x = cell_size_x
        self.cell_size_y = cell_size_y
        self.win = win
        self.num_cells = self.num_rows * self.num_cols
        self.__cells: list[list[Cell]] = []
        self.visited: list[tuple[int,int]] = []
        self.path: list[tuple[int,int]] = []
        self.solvable: bool = False
        self.drawn: bool = False
        self.__create_cells()
        self.__break_entrance_and_exit()
        self.__draw_maze_r(0, 0)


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
        self.__cells[0][0].has_top_wall = False  
        self.__cells[self.num_cols - 1][self.num_rows - 1].has_bottom_wall = False 
        self.__draw_cell(0, 0)
        self.__draw_cell(self.num_cols - 1, self.num_rows - 1)
        #self.say_walls()

    def __get_walls(self, visited: list[tuple[int,int]]) -> list[tuple[bool,bool,bool,bool]]:
        retList = []
        if not visited:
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

    def get_eldirs(self, col: int, row: int) -> list[str]:
        retLst = []
        walls = self.__get_cell_walls(self.__cells[col][row])
        if walls[0] == False:
            retLst.append("up")
        if walls[1] == False:
            retLst.append("left")
        if walls[2] ==  False:
            retLst.append("right")
        if walls[3] == False:
            retLst.append("down")
        print(f"Before: {retLst}")
        i = 0
        while i < len(retLst):
            print(f"{(col, row)} {retLst[i]} -> {calc_dir_move((col, row), retLst[i])}")
            if calc_dir_move((col, row), retLst[i]) in self.visited:
                print(f"Removing {retLst[i]} of {(col, row)}")
                retLst.remove(retLst[i])
                print(f"After: {retLst}")
                continue
            i += 1
        return retLst
    
    def __get_cell_walls(self, cell: Cell) -> tuple[bool,bool,bool,bool]:
        retList = []
        if not cell:
            return retList
        tupTl = (
            cell.has_top_wall,
            cell.has_left_wall,
            cell.has_right_wall,
            cell.has_bottom_wall
        )
        return tupTl

    def reset_visited(self) -> None:
        self.visited = []
    
    def say_walls(self) -> None:
        wallLst = self.__get_walls(self.visited)
        if not self.visited:
            print(self.__cells[0][0].has_top_wall, self.__cells[0][0].has_bottom_wall)
            print(self.__cells[0][1].has_top_wall, self.__cells[0][1].has_bottom_wall)
            print(self.__cells[1][0].has_top_wall, self.__cells[1][0].has_bottom_wall)
            return
        for cell in range(len(self.visited)):
            print(self.visited[cell], wallLst[cell])
    
    def solve(self):
        self.__draw_solve_r(0, 0)
        return
    
    def __draw_solve_r(self, col: int, row: int) -> bool:
        if col < 0 or row < 0 or col >= self.num_cols or row >= self.num_rows:
            raise Exception("index out of range") 
        if (col, row) not in self.visited:
            self.visited.append((col, row))
        if not self.path or self.path[-1] != (col, row):
            self.path.append((col, row))
        if col == self.num_cols - 1 and row == self.num_rows - 1:
            print("Found exit!")
            print(f"Path: {self.path}")
            return True
        elDirs = self.get_eldirs(col, row)
        print(elDirs, (col, row))
        if col == 0 and row == 0:
            elDirs.remove("up")
        """
        if not elDirs:
            print("No options")
            revVis: list[tuple[int, int]] | None = self.visited.copy()
            revVis.reverse()
            togoIdx = 0
            if revVis:
                revIdx = revVis.index((col, row))
                togoIdx = (len(self.visited) - 1) - revIdx
            print(togoIdx)
            self.__cells[col][row].draw_move(self.__cells[self.visited[togoIdx][0]][self.visited[togoIdx][1]], True)
            self.__animate()
            self.__draw_solve_r(self.visited[togoIdx][0], self.visited[togoIdx][1])
            return False
        """
            
        if not elDirs:
            # Back‑track to the previous cell on the path.
            # If we are at the start of the maze (no previous cell) just stop.
            if len(self.visited) > 1:
                if len(self.path) <= 1:
                    return False
                self.path.pop()
                if not self.path:
                    return False
                prev_col, prev_row = self.path[-1]
                self.__cells[col][row].draw_move(
                    self.__cells[prev_col][prev_row], True)
                self.__animate()
                # Continue the search from the previous cell.
                return self.__draw_solve_r(prev_col, prev_row)
            else:
                # No previous cell – we are stuck at the entrance.
                return False    
            
            """
            lastUseful = currIdx - 1
            while lastUseful:
                if self.get_eldirs(self.visited[lastUseful][0], self.visited[lastUseful][1]):
                    self.__draw_solve_r(self.visited[lastUseful][0], self.visited[lastUseful][1])
                    return False
                lastUseful -= 1
            if currIdx == 0:
                print(f"Success!")
                return True
            revCol, revRow = self.visited[currIdx - 1][0], self.visited[currIdx - 1][1]
            print((currIdx, self.visited[currIdx], (revCol, revRow), self.visited[currIdx - 1]))
            self.__cells[col][row].draw_move(self.__cells[revCol][revRow], True)
            self.__animate()
            self.__draw_solve_r(revCol, revRow)
            return False 
            """
        newDir = random.choice(elDirs)  
        newDest = calc_dir_move((col, row), newDir)
        if newDest == None:
            raise Exception("Error calculating new direction.")
        self.__cells[col][row].draw_move(self.__cells[newDest[0]][newDest[1]], False)
        self.__animate()
        return self.__draw_solve_r(newDest[0], newDest[1])    
        #return False    
            
            
            
    """     
            

            #if len(elDirs) != 0:
                #print(f"Visited cells: {len(self.visited)}\nEligible Directions: {elDirs}")
            if not elDirs:
                #print("No options")
                currIdx = self.visited.index((col, row))
                if currIdx == 0:
                    print(f"Successful draw, solvable: {self.solvable}")
                    self.reset_visited()
                    return
                revCol, revRow = self.visited[currIdx - 1][0], self.visited[currIdx - 1][1]
                #revDir = calc_move_dir(self.visited[currIdx], self.visited[currIdx - 1])
                #print(f"Going back {revDir} to {revCol},{revRow}")
                self.__draw_maze_r(revCol, revRow)
                return
            newDir = random.choice(elDirs)  
            #print(f"Heading: {newDir}")
            match newDir:
                case "down":
                    self.__cells[col][row].has_bottom_wall = False 
                    self.__draw_cell(col, row)
                    self.__cells[col][row + 1].has_top_wall = False 
                    self.__draw_cell(col, row + 1)
                    #self.__cells[col][row].draw_move(self.__cells[col][row + 1], False) 
                    self.__draw_maze_r(col, row + 1)
                    return
                    
                    
                case "up":
                    self.__cells[col][row].has_top_wall = False 
                    self.__draw_cell(col, row)
                    self.__cells[col][row - 1].has_bottom_wall = False 
                    self.__draw_cell(col, row - 1)
                    #self.__cells[col][row - 1].draw_move(self.__cells[col][row], False) 
                    self.__draw_maze_r(col, row - 1)
                    return
                    
                    
                case "left":
                    self.__cells[col][row].has_left_wall = False 
                    self.__draw_cell(col, row)
                    self.__cells[col - 1][row].has_right_wall = False 
                    self.__draw_cell(col - 1, row)
                    #self.__cells[col][row].draw_move(self.__cells[col - 1][row], False) 
                    self.__draw_maze_r(col - 1, row)
                    return
                    
                case "right":
                    self.__cells[col][row].has_right_wall = False 
                    self.__draw_cell(col, row)
                    self.__cells[col + 1][row].has_left_wall = False 
                    self.__draw_cell(col + 1, row)
                    #self.__cells[col][row].draw_move(self.__cells[col + 1][row], False) 
                    self.__draw_maze_r(col + 1, row)                          
                    return 
                    """
    
    def __draw_maze_r(self, col: int, row: int):
        if col < 0 or row < 0 or col >= self.num_cols or row >= self.num_rows:
            raise Exception("index out of range") 
        if (col, row) not in self.visited:
            self.visited.append((col, row))
        if col == self.num_cols - 1 and row == self.num_rows - 1:
            #print(f"Found the exit in {len(self.visited)} moves.")
            self.solvable = True
            #self.say_walls()
            #return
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
        #if len(elDirs) != 0:
            #print(f"Visited cells: {len(self.visited)}\nEligible Directions: {elDirs}")
        if not elDirs:
            #print("No options")
            currIdx = self.visited.index((col, row))
            if currIdx == 0:
                print(f"Successful draw, solvable: {self.solvable}")
                self.reset_visited()
                return
            revCol, revRow = self.visited[currIdx - 1][0], self.visited[currIdx - 1][1]
            #revDir = calc_move_dir(self.visited[currIdx], self.visited[currIdx - 1])
            #print(f"Going back {revDir} to {revCol},{revRow}")
            self.__draw_maze_r(revCol, revRow)
            return
        newDir = random.choice(elDirs)  
        #print(f"Heading: {newDir}")
        match newDir:
            case "down":
                self.__cells[col][row].has_bottom_wall = False 
                self.__draw_cell(col, row)
                self.__cells[col][row + 1].has_top_wall = False 
                self.__draw_cell(col, row + 1)
                #self.__cells[col][row].draw_move(self.__cells[col][row + 1], False) 
                self.__draw_maze_r(col, row + 1)
                return
                
                
            case "up":
                self.__cells[col][row].has_top_wall = False 
                self.__draw_cell(col, row)
                self.__cells[col][row - 1].has_bottom_wall = False 
                self.__draw_cell(col, row - 1)
                #self.__cells[col][row - 1].draw_move(self.__cells[col][row], False) 
                self.__draw_maze_r(col, row - 1)
                return
                
                
            case "left":
                self.__cells[col][row].has_left_wall = False 
                self.__draw_cell(col, row)
                self.__cells[col - 1][row].has_right_wall = False 
                self.__draw_cell(col - 1, row)
                #self.__cells[col][row].draw_move(self.__cells[col - 1][row], False) 
                self.__draw_maze_r(col - 1, row)
                return
                
            case "right":
                self.__cells[col][row].has_right_wall = False 
                self.__draw_cell(col, row)
                self.__cells[col + 1][row].has_left_wall = False 
                self.__draw_cell(col + 1, row)
                #self.__cells[col][row].draw_move(self.__cells[col + 1][row], False) 
                self.__draw_maze_r(col + 1, row)                          
                return                     

    
    def __draw_cell(self, col: int, row: int):
        #ctrCell: tuple[float, float] = (self.cell_size_x / 2, self.cell_size_y / 2)
        frm = Point(int(col * self.cell_size_x + 2), int(row * self.cell_size_y + 2))
        too = Point(int((col + 1) * self.cell_size_x - 2), int((row + 1) * self.cell_size_y - 2))
        self.__cells[col][row].draw(frm, too) 
        
        self.__animate()

    def __animate(self):
        self.win.redraw() 
        time.sleep(MAZ_DRW_TIM / self.num_cells)    
