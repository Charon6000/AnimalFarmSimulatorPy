from Organism import Organism
import random
from abc import abstractmethod
class Animal(Organism):
    def akcja(self):
        x = random.randint(-1,1)
        y = random.randint(-1,1)
        if(x > 0 and x <= self._swiat.width):
            self._prevX = self._x
            self._x+=x
        if(y > 0 and y <= self._swiat.height):
            self._prevY = self._y
            self._y+=y
            
        self._wiek +=1

    def kolizja(self, other):
        if other.getZnak() == self.getZnak():
            self.Spread()

    @abstractmethod
    def getClone(self):
        return Animal(self._x, self._y, self._sila, self._inicjatywa, self._swiat, self._kolor, self._znak)
    
    def goToPrevPos(self):
        self._x = self._prevX
        self._y = self._prevY

    def Spread(self):
        self._swiat.addOrganism(self.getClone())
        self.goToPrevPos()
