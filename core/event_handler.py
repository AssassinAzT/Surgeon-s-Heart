import pygame as pg

class EventHandler:
    def __init__(self) -> None:
        self.eventLog=[]

    def handle(self, event):
        self.eventLog.append(event)
        match(event.type):
            case pg.QUIT:
                pass
            case pg.MOUSEBUTTONDOWN:
                self.handleMouse(event.button)
            case pg.KEYDOWN:
                self.handleKeys(event.key)


    def handleMouse(self, button):
        pass

    def handleKeys(self, key):
        pass