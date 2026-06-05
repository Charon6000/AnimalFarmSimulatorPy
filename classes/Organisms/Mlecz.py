from classes.Source.Plant import Plant
import arcade, random
class Mlecz(Plant):
    def __init__(self, x, y, swiat):
        super().__init__(x, y, 0, swiat, arcade.color.PINK_LAVENDER, "M")

    def getClone(self):
        return Mlecz(self._x, self._y, self._swiat)
    
    def akcja(self):
        for i in range(3):
            if random.randint(1,100) < self.getSpreadingChance():
                self.Spread()
                break
        self._wiek+=1