from ui.widget import Widget

class Switch(Widget):
    def __init__(self, game, config):
        super().__init__(game, config)

        self.value = config.get("value")

    def switch(self):
        options = list(self.config.get('options'))
        value = self.config.get('value')

        index = options.index(value)
        if index+1 > len(options)-1:
            self.value=options[0]
        else:
            self.value=options[index+1]

        self.update()

    def update(self, dt=0):
        self.config["value"] = self.value
        self.config["text"]["content"] = self.value