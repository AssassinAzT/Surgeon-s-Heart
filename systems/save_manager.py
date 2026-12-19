import json
import os

class SaveManager:
    def __init__(self, game) -> None:
        self.game=game

    def saveFile(self, data, slot):
        with open(os.path.join('saves', f'save_{slot}'), 'w') as f:
            json.dump(data, f)

    def loadFile(self, slot):
        with open(os.path.join('saves', f'save_{slot}'), 'r') as f:
            return json.load(f)