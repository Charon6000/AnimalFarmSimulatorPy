import arcade
import math
from arcade.gui import UIManager, UIDropdown, UIBoxLayout, UIFlatButton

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
        
        self.createUI()


    def on_draw(self):
        self.clear()
        
        self.grid.draw()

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
        for x in range(0,self.cols):
            for y in range(0,self.rows):
                w = self.marginLeft/2 + x * (self.cellSize + self.cellSeparator*2)
                h = self.marginTop/2 + y * (self.cellSize + self.cellSeparator*2)

                #potem uzywac metod z Organizmow
                self.grid.append(arcade.shape_list.create_polygon(
                    point_list=[(w+self.cellSize/2,h+self.cellSize/2),(w+self.cellSize/2,h-self.cellSize/2), (w-self.cellSize/2,h-self.cellSize/2),(w-self.cellSize/2,h+self.cellSize/2)],
                    color=(0,0,255)
                ))
                arcade.draw_text(
                    text="Z",
                    x = w,
                    y = h,
                    color=arcade.color.BLACK,
                    font_size=self.cellSize
                )

    def nextTurn(self, event):
        self.turn+=1
        self.drawBoard()
    
    def addOrganism(self, organism):
        self.newOrganismList.append(organism)
    
    def load(self, event):
        pass

    def save(self, event):
        pass
    

