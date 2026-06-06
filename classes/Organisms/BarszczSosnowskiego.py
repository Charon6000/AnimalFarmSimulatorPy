from abc import abstractmethod

from classes.Source.Plant import Plant
from classes.Source.Animal import Animal
from classes.Source.DisplayType import DisplayType
from classes.Organisms.CyberOwca import CyberOwca
import arcade
class BarszczSosnowskiego(Plant):
    def __init__(self, x, y, swiat):
        super().__init__(x, y, 10, swiat, arcade.color.RED_DEVIL, "BS")

    def getClone(self):
        return BarszczSosnowskiego(self._x, self._y, self._swiat)
    
    def kolizja(self, other):
        if isinstance(other, CyberOwca):
            self.setAlive(False)
            print(f"CyberOwca eliminuje Barszcz")
        elif isinstance(other, Animal):
            other.setAlive(False)
            print(f"Barszcz zabija {type(other).__name__}")
        else:
            super().kolizja(other)
    
    def akcja(self):
        super().akcja()
        self.killNeighbours()
    
    def killNeighbours(self):
        for i in range(-1, 2):
            for j in range(-1,2):
                if self._swiat.displayType == DisplayType.GRID:
                    if self.getX()%2 ==1 and i == 1 and j !=0:
                        continue
                    elif i == -1 and j !=0:
                        continue
                        
                
                org = self._swiat.organismOnPosition(self.getX() + i, self.getY()+j)
                if isinstance(org, Animal) and not isinstance(org, CyberOwca):
                    org.setAlive(False)
                    print(f"Barszcz zabija {type(org).__name__}")