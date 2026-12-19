from ui.elements import (button, toggle, switch)

class WidgetFactory:
    def __init__(self, game) -> None:
        self.game = game

        self.widget_types = {
            "button": button.Button,
            "toggle": toggle.Toggle,
            "switch": switch.Switch
        }

    def create(self, config):
        widget_type = config["type"]
        widget_class = self.widget_types.get(widget_type)

        if widget_class is None:
            raise ValueError('Bad widget type '+widget_type)

        return widget_class(self.game, config)