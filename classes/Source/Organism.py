from abc import ABC, abstractmethod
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
        self._znak = znak
        self._wiek = 0

    @abstractmethod
    def akcja(self):
        pass

    @abstractmethod
    def kolizja(self):
        pass

    @abstractmethod
    def rysuj(self,punkty):
        return self.swiat.arcade.shape_list.create_polygon(
                    point_list=punkty,
                    color=self.kolor
                )
    
    def getZnak(self):
        return self._znak
    
    def getX(self):
        return self._x
    
    def getY(self):
        return self._y
                
        
