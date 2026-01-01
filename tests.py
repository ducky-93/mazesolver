import unittest
from graphics import Window, Line, Point, Cell, Maze

class Tests(unittest.TestCase):
    def test_break_entrance_and_exit(self):
        m = Maze(0, 0, 4, 5, 10, 10)

        entrance = m._Maze__cells[0][0]
        exit_cell = m._Maze__cells[4][3]

        self.assertFalse(entrance.has_top_wall)
        self.assertFalse(exit_cell.has_bottom_wall)
    
    def test_reset_cells_visited(self):
        m = Maze(0, 0, 4, 4, 10, 10, seed=0)

        # After maze generation, all cells should be reset to False
        for col in m._Maze__cells:
            for cell in col:
                self.assertFalse(cell.visited)




if __name__ == "__main__":
    unittest.main()