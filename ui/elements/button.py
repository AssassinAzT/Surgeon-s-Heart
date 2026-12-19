from ui.widget import Widget
import pygame as pg

class Button(Widget):
    def __init__(self, game, config) -> None:
        super().__init__(game, config)

        self.text = config.get("text")
        self.action = config.get("action")

    def hover(self):
        pass
