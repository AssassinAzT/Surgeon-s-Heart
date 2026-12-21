import webbrowser

class UIActions:
    def __init__(self, game) -> None:
        self.game = game

        self.actions = {
            "open_scene": self.open_scene,
            "quit_game": self.quit_game,
            "go_back": self.go_back,
            "select_save_slot": self.select_save_slot,
            "toggle": self.toggle,
            "switch": self.switch,
            "open_website": self.open_website
        }

    def execute(self, action, data=None):
        callback = self.actions.get(action)

        if callback is None:
            raise ValueError('Bad action: '+action)

        callback(data)

    def open_scene(self, data):
        self.game.scene_manager.change_scene(data)

    def go_back(self, data):
        lastscene = self.game.scene_manager.last_scene
        if lastscene:
            self.open_scene(lastscene)

    def select_save_slot(self, data):
        print('Chose save '+str(data))

    def toggle(self, data):
        if data.get('type')=='audio':
            setattr(self.game.audio_manager, 'play_'+data.get('args'), (not getattr(self.game.audio_manager, 'play_'+data.get('args'))))
            self.game.audio_manager.checkSettings()

    def switch(self, data):
        match data.get('type'):
            case 'language':
                self.game.language_manager.changeLanguage()

    def open_website(self, data):
        webbrowser.open(data)

    def quit_game(self, data=None):
        self.game.running=False