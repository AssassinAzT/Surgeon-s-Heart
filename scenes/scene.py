class Scene:
    def __init__(self, game) -> None:
        self.game=game
        self.screen=game.screen

    def on_enter(self):
        pass

    def on_exit(self):
        pass

    def handle_events(self):
        pass

    def update(self, dt):
        pass

    def draw(self):
        pass