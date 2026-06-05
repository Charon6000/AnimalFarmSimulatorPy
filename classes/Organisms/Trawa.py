from classes.Source.Plant import Plant
import arcade
class Trawa(Plant):
    def __init__(self, x, y, swiat):
        super().__init__(x, y, 0, swiat, arcade.color.UFO_GREEN, "T")

    def getClone(self):
        return Trawa(self._x, self._y, self._swiat)