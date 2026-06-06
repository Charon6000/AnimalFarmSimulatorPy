from classes.Source.Animal import Animal
import arcade

class Owca(Animal):
    def __init__(self, x, y, swiat):
        super().__init__(x, y, 4, 4, swiat, arcade.color.WHITE, "O")
        self._textKolor=arcade.color.BLACK

    def getClone(self):
        return Owca(self._x, self._y, self._swiat)