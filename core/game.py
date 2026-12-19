import pygame as pg
import sys

#? SYSTEMS
from systems import (asset_manager, audio_manager, save_manager, screen_manager, renderer, language_manager)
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

        self.SCREEN_SIZE=self.screen.get_size()

        self.config = config_manager.ConfigManager()

        # Managers
        self.asset_manager = asset_manager.AssetManager(self)
        self.audio_manager = audio_manager.AudioManager(self)
        self.save_manager = save_manager.SaveManager(self)
        self.scene_manager = screen_manager.SceneManager(self)
        self.ui = ui_manager.UIManager(self)
        self.renderer = renderer.Renderer(self)
        self.ui_actions = ui_actions.UIActions(self)
        self.language_manager = language_manager.LanguageManager(self)


        self.scene_manager.change_scene('title')


    def run(self):
        while self.running:
            dt = self.clock.tick(60) / 1000

            for event in pg.event.get():
                if event.type == pg.QUIT:
                    self.running = False
                else:
                    self.scene_manager.handle_event(event)

            self.scene_manager.update(dt)

            self.screen.fill((0, 0, 0))

            self.scene_manager.draw()

            pg.display.flip()

        pg.quit()
