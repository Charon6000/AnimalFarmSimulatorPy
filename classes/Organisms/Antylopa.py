from classes.Source.Animal import Animal
from classes.Source.DisplayType import DisplayType
import arcade, random
from classes.Organisms import Trawa, Mlecz
class Antylopa(Animal):
    def __init__(self, x, y, swiat):
        super().__init__(x, y, 4, 4, swiat, arcade.color.YELLOW, "A")

    def akcja(self, speed=1):
        super().akcja(2)
        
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

            if org == None or isinstance(org, Trawa.Trawa) or isinstance(org, Mlecz.Mlecz):
                self._x += mv[0]
                self._y += mv[1]
                self.setAlive(True)
                return True
        return False

    def getClone(self):
        return Antylopa(self._x, self._y, self._swiat)\
    
    def isRunningAway(self):
        return random.randint(1,2) == 1;