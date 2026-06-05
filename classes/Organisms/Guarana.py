from classes.Source.Plant import Plant
from classes.Source.Animal import Animal
import arcade, random
class Guarana(Plant):
    def __init__(self, x, y, swiat):
        super().__init__(x, y, 0, swiat, arcade.color.BLUE, "G")

    def getClone(self):
        return Guarana(self._x, self._y, self._swiat)
    
    def kolizja(self, other):
        if isinstance(other, Animal):
            other.raisePower(3)
            self.setAlive(False)
        else:
            super().kolizja(other)