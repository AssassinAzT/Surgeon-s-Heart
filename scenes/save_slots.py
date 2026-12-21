from scenes.scene import Scene

class SaveSlots(Scene):
    def on_enter(self):
        self.name = "save_slots"
        self.game.ui.load_scene(self.name)

    def handle_event(self, event):
        self.game.ui.handle_event(event)

    def draw(self):
        self.game.renderer.draw_scene_images(self.name)
        self.game.ui.update(self.game.dt)
        self.game.ui.draw()
        self.game.renderer.draw_scene_texts(self.name)