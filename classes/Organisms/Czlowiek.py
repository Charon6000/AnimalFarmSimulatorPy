from classes.Source.Animal import Animal
from classes.Source.DisplayType import DisplayType
from classes.Organisms import Trawa, Mlecz
import arcade, random
class Czlowiek(Animal):

    def __init__(self, x, y, swiat):
        super().__init__(x, y, 5, 4, swiat, arcade.color.CREAM, "CZ")
        self.dx, self.dy = 0 , 0
        self.niesmiertelnosc = -1
        self.superColor = arcade.color.RED_PURPLE
        self.normalColor = arcade.color.CREAM
        self._textKolor = arcade.color.BLACK

    def akcja(self, speed=1):
        self.inputSystem()
        self._prevX = self.getX()
        self._prevY = self.getY()

        nx = self.getX() + self.dx
        ny = self.getY() + self.dy
        org = self._swiat.organismOnPosition(nx, ny)
        if nx >= 0 and nx < self._swiat.getCols() and ny >=0 and ny < self._swiat.getRows():
            self._x = nx
            self._y = ny

            if org != None:
                if org.getSila() < self.getSila() or self.niesmiertelnoscAvailable() == False:
                    self.kolizja(org)
                else:
                    self.RunAway()
                    
        self.niesmiertelnosc-=1
        self._wiek+=1
        if self.niesmiertelnoscAvailable():
            self._kolor = self.superColor
        else:
            self._kolor = self.normalColor

    def getClone(self):
        return None
    
    def niesmiertelnoscAvailable(self):
        return self.niesmiertelnosc>=0
    
    def ActivateNiesmiertelnosc(self):
        if self.niesmiertelnosc <= -5:
            self.niesmiertelnosc = 5
            print("Aktywowano niersmiertelnosc")

    def RunAway(self):
        moveList = [[1,0],[-1,0],[0,1],[0,-1]]
        if self._swiat.displayType == DisplayType.GRID:
            if self.getY()%2 ==1:
                moveList +=[[1,-1],[1,1]]
            else:
                moveList +=[[-1,1],[-1,-1]]
        random.shuffle(moveList)

        for mv in moveList:
            if self.getX() + mv[0] < 0 or self.getX() + mv[0] > self._swiat.getCols():
                continue
            if self.getY() + mv[1] < 0 or self.getY() + mv[1] > self._swiat.getRows():
                continue

            org = self._swiat.organismOnPosition(self.getX() + mv[0], self.getY() + mv[1])
            self._x += mv[0]
            self._y += mv[1]
            if org == None or isinstance(org, Trawa.Trawa) or isinstance(org, Mlecz.Mlecz):
                self.setAlive(True)
                return

    def inputSystem(self):
        match(self._swiat.key):
            case arcade.key.UP:
                self.dy = 1
                self.dx = 0
            case arcade.key.DOWN:
                self.dy =-1
                self.dx =0
            case arcade.key.RIGHT:
                self.dy =0
                self.dx = 1
            case arcade.key.LEFT:
                self.dy = 0
                self.dx = -1
            case arcade.key.ESCAPE:
                self.dy = 0
                self.dx = 0
                self.ActivateNiesmiertelnosc()                
