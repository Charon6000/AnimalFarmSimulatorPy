from classes.Manager.Swiat import Swiat
from classes.Source.DisplayType import DisplayType

class Grid(Swiat):
    def __init__(self, cols, rows, cellSize=20):
        super().__init__(cols, rows, cellSize, DisplayType.GRID)