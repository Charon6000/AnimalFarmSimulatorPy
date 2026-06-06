from classes.Source.Animal import Animal
import arcade, math
class CyberOwca(Animal):
    def __init__(self, x, y, swiat):
        super().__init__(x, y, 10, 4, swiat, arcade.color.ELECTRIC_VIOLET, "CO")
        self._searchForBS = True
    
    def akcja(self, speed=1):
        barszcze = self._swiat.BSonBoard()
        self._searchForBS = len(barszcze) != 0

        if self._searchForBS:
            self.gotoBarszcz(barszcze)
            self._kolor=arcade.color.ELECTRIC_VIOLET
            self._textKolor = arcade.color.WHITE
            self._znak = "CO"
        else:
            self._kolor=arcade.color.WHITE
            self._textKolor = arcade.color.BLACK
            self._znak = "O"
            super().akcja(speed)

    def kolizja(self, other):
        if type(other).__name__ == "BarszczSosnowskiego":
            other.setAlive(False)
        else:
            super().kolizja(other)

    def findNearestBarszcz(self, barszcze):
        odleglosci = {}
        for barszcz in barszcze:
            odleglosci[barszcz] = math.sqrt((barszcz.getX() - self.getX())**2 + (barszcz.getY() - self.getY())**2)
        odleglosci = sorted(odleglosci.items(), key=lambda x: x[1])

        return odleglosci[0][0]
    
    def gotoBarszcz(self, barszcze):
        barszcz = self.findNearestBarszcz(barszcze)
        dx = barszcz.getX() - self.getX()
        dy = barszcz.getY() - self.getY()

        dl = math.sqrt(dx**2 + dy**2)

        if dl == 0:
            return

        dx /= dl
        dy /= dl

        nx = self._x + round(dx)
        ny = self._y + round(dy)
        org = self._swiat.organismOnPosition(nx,ny)
        self._x = nx
        self._y = ny
        if org != None:
            org.kolizja(self)

    def getClone(self):
        return CyberOwca(self._x, self._y, self._swiat)
    