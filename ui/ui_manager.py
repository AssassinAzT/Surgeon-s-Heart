from ui.widget_factory import WidgetFactory

class UIManager:
    def __init__(self, game) -> None:
        self.game=game
        self.screen=game.screen

        self.factory = WidgetFactory(game)
        self.widgets = {}

    def load_scene(self, scene_name):
        self.widgets.clear()

        configs = self.game.config.get("widgets").get(
            scene_name, []
        )

        for config in configs:
            widget = self.factory.create(config)
            self.widgets[widget.id] = widget

    def handle_event(self, event):
       for widget in list(self.widgets.values()):
            widget.handle_event(event)

    def update(self, dt):
        for widget in self.widgets.values():
            if hasattr(widget, "update"):
                widget.update(dt)
            widget.update_anim(dt)

    def draw(self):
        for widget in self.widgets.values():
            widget.draw()

    def get_widget(self, widget_id):
        return self.widgets.get(widget_id)