from classes.Source.Plant import Plant
from classes.Source.Animal import Animal
import arcade, random
class WilczeJagody(Plant):
    def __init__(self, x, y, swiat):
        super().__init__(x, y, 99, swiat, arcade.color.MAGENTA, "WJ")

    def getClone(self):
        return WilczeJagody(self._x, self._y, self._swiat)
    
    def kolizja(self, other):
        if isinstance(other, Animal):
            other.setAlive(False)
        else:
            super().kolizja(other)
    
    def akcja(self):
        super().akcja()
        self.killNeighbours()
    
    def killNeighbours(self):
        for i in range(-1, 2):
            for j in range(-1,2):
                org = self._swiat.organismOnPosition(self.getX() + i, self.getY()+j)
                if isinstance(org, Animal):
                    org.setAlive(False)