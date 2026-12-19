import json
from pathlib import Path

class ConfigManager:
    def __init__(self):
        self.data_path = Path(__file__).parent.parent / "data"

        self.configs = {
            "images": self.load_json("images.json"),
            "sounds": self.load_json("sounds.json"),
            "texts": self.load_json("texts.json"),
            "widgets": self.load_json("widgets.json"),
            "upgrades": self.load_json("upgrades.json"),
            "languages": self.load_json("languages.json")
        }

    def load_json(self, filename):
        path = self.data_path / filename

        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    def get(self, config_name):
        return self.configs.get(config_name)