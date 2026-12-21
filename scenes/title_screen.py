from scenes.scene import Scene

class TitleScreen(Scene):
    def on_enter(self):
        self.name = "title"
        self.game.ui.load_scene(self.name)

        if self.game.scene_manager.current_region != 'main_menu':
            self.game.audio_manager.loadAndPlay('menu_music')
            self.game.scene_manager.current_region = 'main_menu'

    def handle_event(self, event):
        self.game.ui.handle_event(event)

    def draw(self):
        self.game.renderer.draw_scene_images(self.name)
        self.game.ui.update(self.game.dt)
        self.game.ui.draw()
        self.game.renderer.draw_scene_texts(self.name)