from classes.Source.Plant import Plant
from classes.Source.Animal import Animal
import arcade, random
class BarszczSosnowskiego(Plant):
    def __init__(self, x, y, swiat):
        super().__init__(x, y, 10, swiat, arcade.color.RED_DEVIL, "BS")

    def getClone(self):
        return BarszczSosnowskiego(self._x, self._y, self._swiat)
    
    def kolizja(self, other):
        if isinstance(other, Animal):
            other.setAlive(False)
        else:
            super().kolizja(other)