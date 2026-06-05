import arcade
import math
from arcade.gui import UIManager, UIDropdown, UIBoxLayout, UIFlatButton
import random

from classes.Organisms import Wilk, Owca, Antylopa, Lis, Zolw, Trawa, Mlecz, BarszczSosnowskiego, Guarana, WilczeJagody
from classes.Source.Organism import Organism

class Swiat(arcade.Window):
    organismList = []
    newOrganismList = []
    
    def __init__(self, cols, rows, cellSize=30):
        calc_height =rows*cellSize*1.5
        calc_width = cols*cellSize*2
        self.marginTop = int(0.1 * calc_height)
        self.marginLeft = int(0.1 * calc_width)
        win_width = int(calc_width+ self.marginLeft*2)
        win_height= int(calc_height + self.marginTop*2)
        
        super().__init__(win_width, win_height, "Wirtualny Świat")
        arcade.set_background_color(arcade.color.AMAZON)

        self.cellSeparator=int(cellSize/3)
        self.rows = rows
        self.cols = cols
        self.cellSize=cellSize
        self.height = win_height
        self.width = win_width
        self.turn = 0

        self.OrganismClasses = [
            Wilk.Wilk,
            Owca.Owca,
            Antylopa.Antylopa,
            Lis.Lis,
            Zolw.Zolw,
            Mlecz.Mlecz,
            Trawa.Trawa,
            BarszczSosnowskiego.BarszczSosnowskiego,
            Guarana.Guarana,
            WilczeJagody.WilczeJagody
        ]
        
        self.createUI()
        self.generateOrganisms(10)

    def on_draw(self):
        self.clear()
        
        self.grid.draw()

        for org in self.organismList:
            if org.isAlive():
                w = self.marginLeft/2 + org.getX() * (self.cellSize + self.cellSeparator*2)
                h = self.marginTop/2 + org.getY() * (self.cellSize + self.cellSeparator*2)
                
                arcade.draw_text(
                    text=org.getZnak(),
                    x=w - self.cellSize/4, 
                    y=h - self.cellSize/4,
                    color=org.getTextColor(),
                    font_size=self.cellSize/2,
                    bold=True
                )

        arcade.draw_text(
            text="Hubert Witkowski 207985",
            x = self.marginLeft,
            y = self.height - self.marginTop/2,
            color=arcade.color.BABY_BLUE,
            font_size=self.cellSize
        )

        arcade.draw_text(
            text=f"Tura: {self.turn}",
            x = self.width-self.marginLeft*2,
            y = self.height - self.marginTop/2,
            color=arcade.color.BABY_BLUE,
            font_size=self.cellSize
        )

        self.manager.draw()
    
    def createUI(self):
        self.manager = UIManager()
        self.manager.enable()
        self.buttonView = UIBoxLayout(x=self.width-self.marginLeft*2,y=self.height-self.marginTop*5)
        self.grid = arcade.shape_list.ShapeElementList()
        comboBox = UIDropdown(
            default="Wilk",
            options=["Wilk", "Owca", "CyberOwca", "Lis", "Zolw","Antylopa", "Trawa", "Mlecz", "Guarana", "Wilcze Jagody", "Barszcz Sosnowskiego"],
            width=self.marginLeft*1.5,
            height=self.marginTop/math.sqrt(3)
        )

        turnButton = UIFlatButton(text="Nastepna tura", width=self.marginLeft*1.5, height=self.marginTop/math.sqrt(3))
        turnButton.on_click = self.nextTurn

        saveButton = UIFlatButton(text="Zapisz", width=self.marginLeft*1.5, height=self.marginTop/math.sqrt(3))
        saveButton.on_click = self.save

        loadButton = UIFlatButton(text="Wczytaj", width=self.marginLeft*1.5, height=self.marginTop/math.sqrt(3))
        loadButton.on_click = self.load


        self.buttonView.add(turnButton)
        self.buttonView.add(comboBox)
        self.buttonView.add(saveButton)
        self.buttonView.add(loadButton)

        self.manager.add(self.buttonView)

    def drawBoard(self):
        self.grid.clear()
        
        for x in range(self.cols):
            for y in range(self.rows):
                w = self.marginLeft/2 + x * (self.cellSize + self.cellSeparator*2)
                h = self.marginTop/2 + y * (self.cellSize + self.cellSeparator*2)
                self.grid.append(arcade.shape_list.create_rectangle_outline(
                    center_x=w,
                    center_y=h,
                    width=self.cellSize,
                    height=self.cellSize,
                    color=arcade.color.DARK_GRAY,
                    border_width=2
                ))

        for org in self.organismList:
            if org.isAlive():
                w = self.marginLeft/2 + org.getX() * (self.cellSize + self.cellSeparator*2)
                h = self.marginTop/2 + org.getY() * (self.cellSize + self.cellSeparator*2)
                square_points = [(w+self.cellSize/2,h+self.cellSize/2),(w+self.cellSize/2,h-self.cellSize/2), (w-self.cellSize/2,h-self.cellSize/2),(w-self.cellSize/2,h+self.cellSize/2)]
                self.grid.append(org.rysuj(square_points))

    def nextTurn(self, event):
        self.turn+=1
        
        for i in self.organismList:
            if i.isAlive():
                i.akcja()

        self.organismList +=self.newOrganismList
        self.newOrganismList.clear()
        self.deleteDead()
        
        self.drawBoard()
    
    def addOrganism(self, organism):
        self.newOrganismList.append(organism)
    
    def load(self, event):
        pass

    def save(self, event):
        pass
    
    def generateOrganisms(self, num):
        for i in range(num):
            x = random.randint(0,self.getCols()-1)
            y = random.randint(0,self.getRows()-1)
            org = random.choice(self.OrganismClasses)
            self.addOrganism(org(x, y, self))

    def organismOnPosition(self,x, y)->Organism:
        for i in range(len(self.organismList)):
            if self.organismList[i].getX() == x and self.organismList[i].getY() == y:
                return self.organismList[i]
        for i in range(len(self.newOrganismList)):
            if self.newOrganismList[i].getX() == x and self.newOrganismList[i].getY() == y:
                return self.newOrganismList[i]
        return None

    def deleteDead(self):
        self.organismList = [org for org in self.organismList if org.isAlive()]

    def getCols(self):
        return self.cols
    
    def getRows(self):
        return self.rows