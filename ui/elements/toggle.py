from ui.widget import Widget

class Toggle(Widget):
    def __init__(self, game, config):
        super().__init__(game, config)

        self.checked = config.get('checked')
        self.desc = config.get('label')

        self.update()

    def toggle(self):
        self.checked = not self.checked
        self.update()

    def update(self, dt=0):
        self.config["checked"] = self.checked
        self.config["image"] = "toggle_"+str(self.checked).lower()

        self.image = self.game.asset_manager.get_image(self.config["image"])