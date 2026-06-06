from classes.Source.Plant import Plant
from classes.Source.Animal import Animal
import arcade
class WilczeJagody(Plant):
    def __init__(self, x, y, swiat):
        super().__init__(x, y, 99, swiat, arcade.color.MAGENTA, "WJ")

    def getClone(self):
        return WilczeJagody(self._x, self._y, self._swiat)
    
    def kolizja(self, other):
        if isinstance(other, Animal):
            other.setAlive(False)
            print(f"Jagody zabijaja {type(org).__name__}")
        else:
            super().kolizja(other)