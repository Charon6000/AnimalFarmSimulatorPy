from classes.Source.Animal import Animal
import arcade, random

class Zolw(Animal):
    def __init__(self, x, y, swiat):
        super().__init__(x, y, 2, 1, swiat, arcade.color.GREEN, "Z")

    def akcja(self, speed=1):
        if random.randint(1,4) == 1:
            super().akcja
        else:
            self._wiek+=1

    def getClone(self):
        return Zolw(self._x, self._y, self._swiat)
    
    def isParying(self,other):
        return isinstance(other, Animal) and other.getSila() < 5