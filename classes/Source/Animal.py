from classes.Source.Organism import Organism
from abc import abstractmethod
import random

class Animal(Organism):

    def akcja(self, speed=1):
        nx = random.randint(-speed,speed) + self._x
        ny = random.randint(-speed,speed) + self._y
        self._prevX = self._x
        self._prevY = self._y


        org = self._swiat.organismOnPosition(nx, ny)
        if(nx >= 0 and nx < self._swiat.getRows() and ny >= 0 and ny< self._swiat.getCols()):
            self._x=nx
            self._y=ny
            if org != None:
                self.kolizja(org)
            
        self._wiek +=1

    def kolizja(self, other):
        if other == self or other.isAlive() == False:
            return
        if type(other).__name__ == type(self).__name__:
            self.Spread()
            return
        className = type(other).__name__
        thisName = type(self).__name__
        
        match(className):
            case "Zolw":
                if other.isParying(self):
                    print(f"Zolw blokuje atak")
                    self.goToPrevPos()
                    return
            case "Czlowiek":
                if other.niesmiertelnoscAvailable() and self.getSila() > other.getSila():
                    print(f"Czlowiek ucieka przed {thisName}")
                    other.RunAway()
                    return
            case "Antylopa":
                if other.isRunningAway():
                    print(f"Antylopa ucieka przed {thisName}")
                    other.RunAway()
                    return
            case "Guarana":
                print(f"{thisName} zjada Guarane")
                self.raisePower(3)
                other.setAlive(False)
                return  
            case "WilczeJagody"|"BarszczSosnowskiego":
                print(f"{className} i {thisName} zjadaja sie wzajemnie")
                other.setAlive(False)
                self.setAlive(False)
                return  
            
            case "Trawa"|"Mlecz":
                return
        if other.getSila() >= self.getSila():
            self.setAlive(False)
            print(f"{thisName} umiera od {className}")
        else:
            other.setAlive(False)
            print(className, f"umiera od {thisName}")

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