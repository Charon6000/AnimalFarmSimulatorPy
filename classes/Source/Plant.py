from classes.Source.Organism import Organism
import random
from abc import abstractmethod

class Plant(Organism):
    spreadingChance = 10
    
    def __init__(self, x, y, sila, swiat, kolor, znak):
        super().__init__(x, y, sila, 0, swiat, kolor, znak)

    def akcja(self):
        if random.randint(0,100) < self.getSpreadingChance():
            self.Spread()
        self._wiek+=1

    def kolizja(self, other):
        if other == self or other.isAlive() == False:
            return
        
        if other.getSila() >= self.getSila():
            self.setAlive(False)
            print(f"{type(other).__name__} zabija {type(self).__name__}")
        else:
            other.setAlive(False)
            print(f"{type(self).__name__} zabija {type(other).__name__}")

    def getSpreadingChance(self) -> int:
        return self.spreadingChance

    @abstractmethod
    def getClone(self):
        return Plant(self._x, self._y, self._sila, self._swiat, self._kolor, self._znak)

    def Spread(self) -> None:
        moveList = [[1,1], [1,0],[1,-1],[-1,1],[-1,0],[-1,-1],[0,1],[0,-1]]
        random.shuffle(moveList)

        for mv in moveList:
            if self.getX() + mv[0] < 0 or self.getX() + mv[0] >= self._swiat.getCols():
                continue
            if self.getY() + mv[1] < 0 or self.getY() + mv[1] >= self._swiat.getRows():
                continue

            org = self._swiat.organismOnPosition(self.getX() + mv[0], self.getY() + mv[1])
            plant = self.getClone()
            plant._x += mv[0]
            plant._y += mv[1]
            self._swiat.addOrganism(plant)
            if org != None:
                if type(org).__name__ == type(self).__name__:
                    plant.setAlive(False)
                    return
                org.kolizja(plant)
            return
