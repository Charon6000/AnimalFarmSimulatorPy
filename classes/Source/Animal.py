from classes.Source.Organism import Organism
from abc import abstractmethod
import random

class Animal(Organism):

    def akcja(self, speed=1):
        nx = random.randint(-speed,speed) + self._x
        ny = random.randint(-speed,speed) + self._y

        org = self._swiat.organismOnPosition(nx, ny)
        if(nx >= 0 and nx < self._swiat.getRows() and ny > 0 and ny< self._swiat.getCols()):
            self._prevX = self._x
            self._x=nx
            self._prevY = self._y
            self._y=ny
            if org != None:
                self.kolizja(org)
            
        self._wiek +=1

    def kolizja(self, other):
        if other == self or other.isAlive() == False:
            return
        if other.getZnak() == self.getZnak():
            self.Spread()
            return
        className = type(other).__name__
        
        match(className):
            case "Zolw":
                if other.isParying(self):
                    self.goToPrevPos()
                    return
            case "Czlowiek":
                if other.niesmiertelnoscAvailable() and self.getSila() < other.getSila():
                    other.RunAway()
                    return
            case "Antylopa":
                if other.isRunningAway():
                    other.RunAway()
                    return
            case "Guarana":
                self.raisePower(3)
                other.setAlive(False)
                return  
            case "WilczeJagody"|"BarszczSosnowskiego":
                other.setAlive(False)
                self.setAlive(False)
                return  
            
            case "Trawa"|"Mlecz":
                return
            case _:
                if other.getSila() >= self.getSila():
                    self.setAlive(False)
                else:
                    other.setAlive(False)

    @abstractmethod
    def getClone(self):
        return Animal(self._x, self._y, self._sila, self._inicjatywa, self._swiat, self._kolor, self._znak)
    
    def goToPrevPos(self):
        self._x = self._prevX
        self._y = self._prevY

    def Spread(self):
        nx = random.randint(-1,1) + self._x
        ny = random.randint(-1,1) + self._y
        org = self._swiat.organismOnPosition(nx,ny)
        if org == None or org.isAlive() == False:
            clone = self.getClone()
            clone._x = nx
            clone._y = ny
            self._swiat.addOrganism(clone)
        self.goToPrevPos()

    def raisePower(self,num):
        self._sila += num