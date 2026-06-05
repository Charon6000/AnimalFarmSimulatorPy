from classes.Source.Organism import Organism
import random
from abc import abstractmethod
class Animal(Organism):
    def akcja(self):
        x = random.randint(-1,1)
        y = random.randint(-1,1)
        if(self._x +x > 0 and self._x +x < self._swiat.getRows()):
            self._prevX = self._x
            self._x+=x
        if(self._y +y > 0 and self._y +y < self._swiat.getCols()):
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
