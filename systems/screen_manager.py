from scenes.title_screen import TitleScreen
from scenes.options import Options
from scenes.save_slots import SaveSlots

import pygame as pg

class SceneManager:
    def __init__(self, game):
        self.game = game
        self.current_scene = None
        self.last_scene = None

        self.scenes = {
            "title": TitleScreen,
            "options": Options,
            "save_slots": SaveSlots
        }


        self.current_region = None
        self.regions = {
            'main_menu': {
                'title',
                'options',
                'save_slots'
            }
        }

    def change_scene(self, scene_name):
        if self.current_scene:
            self.current_scene.on_exit()
            self.last_scene=self.current_scene.name

        scene_class = self.scenes[scene_name]
        self.current_scene = scene_class(self.game)

        self.current_scene.on_enter()

    def handle_event(self, event):
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_m:
                self.change_scene('title')
            if event.key == pg.K_ESCAPE:
                self.game.running = False

        if self.current_scene:
            self.current_scene.handle_event(event)

    def update(self, dt):
        if self.current_scene:
            self.current_scene.update(dt)

    def draw(self):
        if self.current_scene:
            self.current_scene.draw()