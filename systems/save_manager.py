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

        self.loadPrefrences()

    def loadPrefrences(self):
        with open(self.save_dir / "prefrences.json", "r") as f:
            data = json.load(f)

            # Audio
            for pref in data.get("audio"):
                print(pref)
                setattr(self.game.audio_manager, pref.get("name"), pref.get("value"))

            setattr(self.game.language_manager, "language", data.get("language"))


    def savePrefrences(self):
        pass

    def saveFile(self, data, slot):
        path = self.save_dir / f"save_{slot}.json"

        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f)

    def loadFile(self, slot):
        path = self.save_dir / f"save_{slot}.json"

        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    def getData(self, payload):
            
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

