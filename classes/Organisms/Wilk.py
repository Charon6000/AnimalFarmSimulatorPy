from classes.Source.Animal import Animal
import arcade

class Wilk(Animal):
    def __init__(self, x, y, swiat):
        super().__init__(x, y, 9, 5, swiat, arcade.color.BLACK, "W")

    def getClone(self):
        return Wilk(self._x, self._y, self._swiat)