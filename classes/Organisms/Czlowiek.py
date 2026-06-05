from classes.Source.Animal import Animal
import arcade
class Czlowiek(Animal):

    def __init__(self, x, y, swiat):
        super().__init__(x, y, 5, 4, swiat, arcade.color.CREAM, "CZ")
        self.dx, self.dy = 0 , 0
        self.niesmiertelnosc = -1
        self.superColor = arcade.color.BANANA_MANIA
        self.normalColor = arcade.color.CREAM

    def akcja(self, speed=1):
        pass

    def getClone(self):
        return None
    
    def niesmiertelnoscAvailable(self):
        return self.niesmiertelnosc>5
    
    def ActivateNiesmiertelnosc(self):
        if self.niesmiertelnosc <= -5:
            self.niesmiertelnosc = 5

    def RunAway(self):
        pass