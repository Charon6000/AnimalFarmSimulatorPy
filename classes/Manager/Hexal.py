from classes.Manager.Swiat import Swiat
from classes.Source.DisplayType import DisplayType

class Hexal(Swiat):
    def __init__(self, cols, rows, cellSize=20):
        super().__init__(cols, rows, cellSize, DisplayType.HEXAL)