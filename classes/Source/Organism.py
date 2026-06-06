from abc import ABC, abstractmethod
import arcade
class Organism(ABC):

    def __init__(self, x, y, sila, inicjatywa, swiat, kolor, znak):
        self._x = x
        self._y = y
        self._prevX = x
        self._prevY = y
        self._sila = sila
        self._inicjatywa = inicjatywa
        self._swiat = swiat
        self._kolor = kolor
        self._textKolor = arcade.color.WHITE
        self._znak = znak
        self._wiek = 0
        self._isAlive = True

    @abstractmethod
    def akcja(self):
        pass

    @abstractmethod
    def kolizja(self):
        pass

    def rysuj(self,punkty):
        return arcade.shape_list.create_polygon(
                    point_list=punkty,
                    color=self._kolor
                )
    
    def getZnak(self):
        return self._znak
    
    def getTextColor(self):
        return self._textKolor
    
    def getX(self):
        return self._x
    
    def getY(self):
        return self._y
    
    def getSila(self):
        return self._sila
    
    def setAlive(self, alive):
        self._isAlive = alive

    def isAlive(self):
        return self._isAlive

    def toJson(self):
        return{
            "class":    type(self).__name__,
            "x":    self.getX(),
            "y": self.getY(),
            "sila": self.getSila(),
            "wiek": self._wiek,
        }
        
