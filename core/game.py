import pygame as pg
import sys

#? SYSTEMS
from systems import (asset_manager, audio_manager, save_manager, screen_manager, renderer, language_manager, animation_manager)
from ui import ui_manager, ui_actions
from core import config_manager

class Game:
    def __init__(self) -> None:
        pg.init()

        if sys.platform == "android":
            self.screen = pg.display.set_mode((0,0), pg.FULLSCREEN)
        else:
            self.screen = pg.display.set_mode((1920, 1080))

        self.clock = pg.time.Clock()
        self.running = True

        self.fps = 0
        self.fps_max = 0

        self.SCREEN_SIZE=self.screen.get_size()

        self.config = config_manager.ConfigManager()

        # Managers
        self.asset_manager = asset_manager.AssetManager(self)
        self.audio_manager = audio_manager.AudioManager(self)
        self.language_manager = language_manager.LanguageManager(self)
        self.save_manager = save_manager.SaveManager(self)
        self.scene_manager = screen_manager.SceneManager(self)
        self.ui = ui_manager.UIManager(self)
        self.renderer = renderer.Renderer(self)
        self.ui_actions = ui_actions.UIActions(self)
        self.animation_manager = animation_manager.AnimationManager(self)

        self.scene_manager.change_scene('title')


    def run(self):
        while self.running:
            self.dt = self.clock.tick() / 1000

            for event in pg.event.get():
                if event.type == pg.QUIT:
                    self.running = False
                else:
                    self.scene_manager.handle_event(event)

            self.scene_manager.update(self.dt)

            self.screen.fill((0, 0, 0))

            self.scene_manager.draw()

            pg.display.flip()

        pg.quit()

    def getData(self, payload):
        if payload.get("item")=="fps":
            self.fps = round(1/self.dt, 2)

            if self.fps > self.fps_max:
                self.fps_max=self.fps

            return {"item": "fps", "value": f"max.{self.fps_max} / {self.fps}"}
        else:
            print("unknown item")
