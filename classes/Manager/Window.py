import arcade
from arcade.gui import UIManager, UIAnchorLayout, UIBoxLayout, UIFlatButton

class Window(arcade.Window):
    def __init__(self, width, height):
        super().__init__(width, height, "Wirtualny Świat")
        arcade.set_background_color(arcade.color.AMAZON)

        self.manager = UIManager()
        self.manager.enable()

        self.buttonView = UIAnchorLayout()
        self.gridView = UIBoxLayout()

        turnButton = UIFlatButton(text="Nastepna tura", width=200, height=40)

        self.buttonView.add(turnButton)

        self.manager.add(self.buttonView)
        self.manager.add(self.gridView)

    def on_draw(self):
        self.clear()

        arcade.draw_text(
            text="Hubert Witkowski 207985",
            x = 20,
            y = self.height - 40,
            color=arcade.color.BABY_BLUE,
            font_size=20
        )

        self.manager.draw()
    

