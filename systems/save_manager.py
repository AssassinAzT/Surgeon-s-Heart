import json
import os
import sys
from pathlib import Path


class SaveManager:
    def __init__(self, game) -> None:
        self.game = game

        if sys.platform == "android":
            save_dir = Path(os.environ["ANDROID_PRIVATE"]) / "saves"
        else:
            save_dir = Path(__file__).parent.parent / "saves"

        save_dir.mkdir(parents=True, exist_ok=True)
        self.save_dir = save_dir

    def saveFile(self, data, slot):
        path = self.save_dir / f"save_{slot}.json"

        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f)

    def loadFile(self, slot):
        path = self.save_dir / f"save_{slot}.json"

        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    def getData(self, payload):
            print("getting data with payload: ", payload)
            
            save = payload.get("from")
            item = payload.get("item")

            saveData = {}

            path = self.save_dir / save
            with open(path) as f:
                saveData = json.load(f) 

            result = {
                "save": save,
                "item": item,
                "value": saveData.get(item)
            }
    
            return result

