#tests
import unittest
from main import Maze

class Tests(unittest.TestCase):
    def test_maze_create_cells(self):
        num_cols = 12
        num_rows = 10
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10, None)
        self.assertEqual(
            len(m1._Maze__cells), # type: ignore
            num_cols,
        )
        self.assertEqual(
            len(m1._Maze__cells[0]), # type: ignore
            num_rows * num_cols,
        )

freek = Tests()
freek.test_maze_create_cells()

if __name__ == "__main__":
    unittest.main()