#tests
import unittest
import random
from main import Maze
from classes import Window

class Tests(unittest.TestCase):
    def setUp(self):
        self.num_cols = random.randint(1, 20)
        self.num_rows = random.randint(1, 20)
        #print(f"Making maze with {num_cols} columns and {num_rows} rows.")
        self.win = Window(320, 240)
        self.maze = Maze(self.num_rows, self.num_cols, 320 / self.num_cols, 240 / self.num_rows, self.win)
        
    
    def test_maze_create_cells_cols(self):
        self.assertEqual(
                self.maze.num_cols,
                self.num_cols,
            )
        
    def test_maze_create_cells_num(self):    
        self.assertEqual(
                self.maze.num_cells, 
                self.num_rows * self.num_cols,
            )
        
    def test_maze_doors_entry(self):
        #print("Looking for entrance...")
        self.assertEqual(
                self.maze._Maze__cells[0][0].has_top_wall, # pyright: ignore
                False,
        )
        
    def test_maze_doors_exit(self):
        #print("Looking for exit...")
        self.assertEqual(
            self.maze._Maze__cells[self.num_cols - 1][self.num_rows - 1].has_bottom_wall, # pyright: ignore 
            False,
        )
        
if __name__ == "__main__":
    unittest.main()