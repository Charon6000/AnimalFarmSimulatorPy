import random, tkinter, json, arcade, math
from arcade.gui import UIManager, UIDropdown, UIBoxLayout, UIFlatButton
from tkinter import filedialog
from classes.Organisms import BarszczSosnowskiego, WilczeJagody, Wilk, Owca, Antylopa, Lis, Zolw, Trawa, Mlecz, Guarana, Czlowiek, CyberOwca
from classes.Source import Organism, Animal, DisplayType

class Swiat(arcade.Window):
    
    def __init__(self, cols, rows, cellSize=20, displayType = DisplayType.DisplayType.GRID):
        calc_height =rows*cellSize*1.85
        calc_width = cols*cellSize*2.5
        self.marginTop = int(0.1 * calc_height)
        self.marginLeft = int(0.1 * calc_width)
        win_width = int(calc_width+ self.marginLeft*2)
        win_height= int(calc_height + self.marginTop*2)
        self.displayType = displayType
        super().__init__(win_width, win_height, "Wirtualny Świat")
        arcade.set_background_color(arcade.color.AMAZON)

        self.cellSeparator= int(cellSize/2)
        self.rows = rows
        self.cols = cols
        self.cellSize=cellSize
        self.height = win_height
        self.width = win_width
        self.turn = 0
        self.key = arcade.key.UP
        self.organismList = []
        self.newOrganismList = []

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
            WilczeJagody.WilczeJagody,
            CyberOwca.CyberOwca
        ]
        
        self.createUI()
        self.generateOrganisms(10)
        self.addOrganism(Czlowiek.Czlowiek(self.cols//2, self.rows//2, self))
        self.square_points = lambda w,h: [(w+self.cellSize,h+self.cellSize),(w+self.cellSize,h-self.cellSize), (w-self.cellSize,h-self.cellSize),(w-self.cellSize,h+self.cellSize)]
        self.hexal_points = lambda w,h: [(w+self.cellSize,h+self.cellSize/2),(w+self.cellSize,h-self.cellSize/2), (w,h-self.cellSize) ,(w-self.cellSize,h-self.cellSize/2),(w-self.cellSize,h+self.cellSize/2), (w,h+self.cellSize)]
        self.calc_points = self.square_points if self.displayType == DisplayType.DisplayType.GRID else self.hexal_points
        self.nextTurn(None)

    def on_draw(self):
        self.clear()
        
        self.grid.draw()
        self.deleteDead()
        self.drawBoard()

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
    
    def on_key_press(self, key, modifiers):
        match(key):
            case arcade.key.UP | arcade.key.DOWN |arcade.key.RIGHT | arcade.key.LEFT |arcade.key.ESCAPE:
                self.key = key
        self.nextTurn(None)
    
    def on_mouse_press(self, x, y, button, modifiers):
        if self.manager.on_mouse_press(x, y, button, modifiers):
            return
        w = round((x - self.marginLeft/2)/ (self.cellSize + self.cellSeparator*2))
        h = round((y-self.marginTop/2)/ (self.cellSize + self.cellSeparator*2))
        if h%2==1 and self.displayType == DisplayType.DisplayType.HEXAL:
            w = round((x - self.marginLeft/2 - (self.cellSize + self.cellSeparator*2)/2)/ (self.cellSize + self.cellSeparator*2))
        if w < 0 or  w >= self.getCols() or h < 0 or h >= self.getRows():
            return

        print(f"Kliklem w {w} {h}")
        print(f"Wybralem {self.comboBox.value}")

        animal = [k for k in self.OrganismClasses if k.__name__ == self.comboBox.value]
        self.addOrganism(animal[0](w,h,self))

    def createUI(self):
        self.manager = UIManager()
        self.manager.enable()
        self.buttonView = UIBoxLayout(x=self.width-self.marginLeft*2,y=self.height-self.marginTop*5)
        self.grid = arcade.shape_list.ShapeElementList()
        self.comboBox = UIDropdown(
            default="Wilk",
            options=[k.__name__ for k in self.OrganismClasses],
            width=self.marginLeft*1.5,
            height=self.marginTop/math.sqrt(3)
        )

        turnButton = UIFlatButton(text="Nastepna tura", width=self.marginLeft*1.5, height=self.marginTop/math.sqrt(3))
        turnButton.on_click = self.nextTurn

        saveButton = UIFlatButton(text="Zapisz", width=self.marginLeft*1.5, height=self.marginTop/math.sqrt(3))
        saveButton.on_click = self.save

        loadButton = UIFlatButton(text="Wczytaj", width=self.marginLeft*1.5, height=self.marginTop/math.sqrt(3))
        loadButton.on_click = self.load

        self.sliderLabel = arcade.gui.UILabel(
            text = f"Rozmiar komórki {self.cellSize}"
        )
        self.slider = arcade.gui.UISlider(
            value = self.cellSize,
            min_value = 5,
            max_value = 50,
            width = self.marginLeft*1.5,
            height=self.marginTop/math.sqrt(3)
        )

        @self.slider.event("on_change")
        def on_slider_change(event):
            self.sliderLabel.text = f"Rozmiar komórki {int(self.slider.value)}"

        @self.slider.event("on_event")
        def on_slider_event(event):
            if isinstance(event, arcade.gui.UIMouseReleaseEvent):
                rect = self.slider.rect
                if rect.x - rect.width <= event.x <= rect.x + rect.width and rect.y - rect.height <= event.y <= rect.y + rect.height:
                    self.cellSize = int(self.slider.value)
                    self.resizeWindow()
                    print("Zmieniono rozmiar komorek")

        self.displayChange = arcade.gui.UIFlatButton(
            text=self.displayType.name,
            width= self.marginLeft*1.5,
            height = self.marginTop/math.sqrt(3)
            )
        
        @self.displayChange.event("on_click")
        def on_displayChange_click(event):
            if self.displayType == DisplayType.DisplayType.HEXAL:
                self.displayType = DisplayType.DisplayType.GRID 
                self.calc_points = self.square_points
            else:
                self.displayType = DisplayType.DisplayType.HEXAL
                self.calc_points = self.hexal_points

            self.displayChange.text=self.displayType.name
            print("Przelaczono tryb wyswietlania")

        self.buttonView.add(turnButton)
        self.buttonView.add(self.comboBox)
        self.buttonView.add(saveButton)
        self.buttonView.add(loadButton)
        self.buttonView.add(self.sliderLabel)
        self.buttonView.add(self.slider)
        self.buttonView.add(self.displayChange)

        self.manager.add(self.buttonView)

    def drawBoard(self):
        self.grid.clear()
        for x in range(self.cols):
            for y in range(self.rows):
                w = self.marginLeft/2 + x * (self.cellSize + self.cellSeparator*2)
                h = self.marginTop/2 + y * (self.cellSize + self.cellSeparator*2)

                if y%2==1 and self.displayType == DisplayType.DisplayType.HEXAL:
                    w += (self.cellSize + self.cellSeparator*2)/2

                org = self.organismOnPosition(x, y)
                points = self.calc_points(w,h)
                if org != None and org.isAlive():
                    self.grid.append(org.rysuj(points))
                    arcade.draw_text(
                        text=org.getZnak(),
                        x=w - self.cellSize/4, 
                        y=h - self.cellSize/4,
                        color=org.getTextColor(),
                        font_size=self.cellSize/2,
                        bold=True
                    )
                points += [points[0]]
                self.grid.append(arcade.shape_list.create_line_strip(
                    point_list=points,
                    color=arcade.color.DARK_GRAY,
                    line_width=2
                ))

    def nextTurn(self, event):
        self.turn+=1
        self.sortOrganisms()
        
        for i in self.organismList:
            if i.isAlive():
                i.akcja()

        self.organismList +=self.newOrganismList
        self.newOrganismList.clear()
        self.deleteDead()

    def addOrganism(self, organism):
        self.newOrganismList.append(organism)
    
    def load(self, event):
        root = tkinter.Tk()
        root.withdraw()

        root.attributes("-topmost", True)

        file = filedialog.askopenfilename(
            title="Wczytaj plik",
            filetypes=[("Pliki json", "*.json"), ("Wszystkie pliki", "*.*")]
        )

        if file:
            self.swiatFromFile(file)

        root.destroy()
    
    def save(self, event):
        root = tkinter.Tk()
        root.withdraw()

        root.attributes("-topmost", True)

        file = filedialog.askopenfilename(
            title="Zapisz plik",
            filetypes=[("Pliki json", "*.json"), ("Wszystkie pliki", "*.*")]
        )

        if file:
            with open(file, "w") as plik:
                json.dump(self.swiatToJson(), plik, indent=4)
            print(f"Poprawnie zapisano do pliku {file}")
        else:
            print(f"Nie udalo sie zapisac do pliku {file}")

        root.destroy()
    
    def generateOrganisms(self, num):
        for i in range(num):
            x = random.randint(0,self.getCols()-1)
            y = random.randint(0,self.getRows()-1)
            org = random.choice(self.OrganismClasses)
            self.addOrganism(org(x, y, self))

    def sortOrganisms(self):
        self.organismList.sort(key=lambda org: (org._inicjatywa, org._wiek))

    def organismOnPosition(self,x, y)->Organism.Organism:
        self.sortOrganisms()
        roslina = None
        for i in range(len(self.organismList)):
            if self.organismList[i].getX() == x and self.organismList[i].getY() == y:
                if isinstance(self.organismList[i], Animal.Animal):
                    return self.organismList[i]
                else:
                    roslina = self.organismList[i]
        for i in range(len(self.newOrganismList)):
            if self.newOrganismList[i].getX() == x and self.newOrganismList[i].getY() == y:
                if isinstance(self.newOrganismList[i], Animal.Animal):
                    return self.newOrganismList[i]
                else:
                    roslina = self.newOrganismList[i]
        return roslina

    def deleteDead(self):
        self.organismList = [org for org in self.organismList if org.isAlive()]
        self.newOrganismList = [org for org in self.newOrganismList if org.isAlive()]

    def getCols(self):
        return self.cols
    
    def getRows(self):
        return self.rows
    
    def BSonBoard(self):
        return [org for org in self.organismList + self.newOrganismList if isinstance(org, BarszczSosnowskiego.BarszczSosnowskiego)]
    
    def swiatToJson(self):
        return {
            "rows": self.getRows(),
            "cols": self.getCols(),
            "turn": self.turn,
            "cellSize": self.cellSize,
            "displayType": self.displayType.name,
            "orgarnismList":[org.toJson() for org in self.organismList if org.isAlive()],
            "newOrgarnismList":[org.toJson() for org in self.newOrganismList if org.isAlive()]
        }
    
    def swiatFromFile(self, file):
        try:
            with open(file, "r") as plik:
                swiat = json.load(plik)
            self.turn = swiat["turn"]
            self.cols = swiat["cols"]
            self.rows = swiat["rows"]
            self.cellSize=swiat["cellSize"]
            self.displayType= DisplayType.DisplayType.GRID if swiat["displayType"] == "GRID" else DisplayType.DisplayType.HEXAL
            self.organismList.clear()
            self.newOrganismList.clear()
            klasy = {k.__name__ : k for k in self.OrganismClasses + [Czlowiek.Czlowiek]}

            for org in swiat["orgarnismList"]:
                norg = klasy[org["class"]](org["x"], org["y"], self)
                norg._sila = org["sila"]
                norg._wiek = org["wiek"]
                self.organismList.append(norg)

            for org in swiat["newOrgarnismList"]:
                norg = klasy[org["class"]](org["x"], org["y"], self)
                norg._sila = org["sila"]
                norg._wiek = org["wiek"]
                self.newOrganismList.append(norg)

            self.calc_points = self.square_points if self.displayType == DisplayType.DisplayType.GRID else self.hexal_points
            self.resizeWindow()
            
            print(f"Poprawnie wczytano Gre z pliku {file}")
        except FileNotFoundError:
            print(f"Blad wczytywania pliku {file}")

    def resizeWindow(self):
        calc_height =self.rows*self.cellSize*1.85
        calc_width = self.cols*self.cellSize*2.5
        self.marginTop = int(0.1 * calc_height)
        self.marginLeft = int(0.1 * calc_width)
        win_width = int(calc_width+ self.marginLeft*2)
        win_height= int(calc_height + self.marginTop*2)
        self.cellSeparator= int(self.cellSize/2)
        self.set_size(win_width, win_height)
        
        self.manager.clear()
        self.createUI()