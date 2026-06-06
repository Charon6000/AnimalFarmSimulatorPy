from classes.Source.Animal import Animal
from classes.Source.DisplayType import DisplayType
from classes.Organisms import Trawa, Mlecz
import arcade
import random
class Lis(Animal):
    def __init__(self, x, y, swiat):
        super().__init__(x, y, 3, 7, swiat, arcade.color.ORANGE, "L")

    def akcja(self, speed=1):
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

            if org == None or org.getSila() < self.getSila() or isinstance(org, Trawa.Trawa) or isinstance(org, Mlecz.Mlecz):
                self._x += mv[0]
                self._y += mv[1]
                break

        self._wiek+=1

    def getClone(self):
        return Lis(self._x, self._y, self._swiat)