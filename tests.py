#tests
import unittest
import random
from main import Maze

class Tests(unittest.TestCase):
    def test_maze_create_cells(self):
        num_cols = random.randint(1, 20)
        num_rows = random.randint(1, 20)
        print(f"Making maze with {num_cols} columns and {num_rows} rows.")
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10, None)
        try:
            self.assertEqual(
                len(m1._Maze__cells), # type: ignore
                num_cols,
            )
        except:
            print ("Incorrect amount of columns")

        try:
            self.assertEqual(
                len(m1._Maze__cells[0]), # type: ignore
                num_rows * num_cols,
            )
        except:
            print("Incorrect amount of cells.")

    def test_maze_doors(self):
        num_cols = random.randint(1, 20)
        num_rows = random.randint(1, 20)
        m2 = Maze(0, 0, num_rows, num_cols, 10, 10, None)
        print("Looking for entrance...", end="")
        try:
            self.assertEqual(
                m2._Maze__cells[0][0], # pyright: ignore[reportAttributeAccessIssue]
                "no_top",
            )
            print("Found.")
        except:
            print("No entrance.")

        print("Looking for exit...", end="")
        try:
            self.assertEqual(
                m2._Maze__cells[num_cols - 1][num_rows - 1],  # pyright: ignore[reportAttributeAccessIssue]
                "no_top",
            )
            print("Found.")
        except:
            print("No exit.")

freek = Tests()
freek.test_maze_create_cells()
freek.test_maze_create_cells()
freek.test_maze_doors()

if __name__ == "__main__":
    unittest.main()