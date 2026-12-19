from pathlib import Path
import pygame as pg
import os

class Widget:
    def __init__(self, game, config):
        self.game = game
        self.config = config

        self.id = config["id"]
        self.image = None
        self.rect = None

        if "image" in config:
            self.image = self.game.asset_manager.get_image(
                config["image"]
            )

        self.pos = config.get("pos", [0, 0])
        self.scale = config.get("scale", 1)

    def handle_event(self, event):
        if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
            action = self.config.get("action", {}).get("onclick")

            if self.rect and self.rect.collidepoint(event.pos):
                if action:
                    self.active("onclick")

    def active(self, event):
        action = self.config.get("action", {}).get(event)

        if action:
            self.game.audio_manager.playSound('btn_click1')

            if self.config.get('type')=='toggle':
                self.toggle() #type: ignore

            if self.config.get('type')=='switch':
                self.switch() #type: ignore

            self.game.ui_actions.execute(
                action["function"],
                action.get("args")
            )

    def displayText(self):
        text_content = self.config["text"]

        font = pg.font.Font(
            str(
                Path(__file__).parent.parent
                / "assets" / "font" / (text_content["font"] + ".ttf")
            ),
            text_content["size"]
        )

        text = font.render(
            self.game.language_manager.t(text_content["content"]),
            True,
            text_content["color"]
        )

        POS_SCALE = (
            1920 / self.game.SCREEN_SIZE[0],
            1080 / self.game.SCREEN_SIZE[1]
        )

        pos = (
            (self.game.SCREEN_SIZE[0] // 2 + self.pos[0]) * POS_SCALE[0],
            (self.game.SCREEN_SIZE[1] // 2 + self.pos[1]) * POS_SCALE[1]
        )

        text_rect = text.get_rect(center=pos)
        self.game.screen.blit(text, text_rect)

    def displayLabel(self):
        text_content = self.config["label"]
        
        font = pg.font.Font(
            str(
                Path(__file__).parent.parent
                / "assets" / "font" / (text_content["font"] + ".ttf")
            ),
            text_content["size"]
        )

        text = font.render(
            self.game.language_manager.t(text_content["content"]),
            True,
            text_content["color"]
        )

        POS_SCALE = (
            1920 / self.game.SCREEN_SIZE[0],
            1080 / self.game.SCREEN_SIZE[1]
        )

        pos = (
            (self.game.SCREEN_SIZE[0] // 2 + self.pos[0] + self.image.get_size()[0] + 20) * POS_SCALE[0], #type: ignore
            (self.game.SCREEN_SIZE[1] // 2 + self.pos[1] - text.get_rect()[3]/2) * POS_SCALE[1]
        )

        text_rect = text.get_rect(topleft=pos)
        self.game.screen.blit(text, text_rect)

    def draw(self):
        if self.image is not None:
            image = pg.transform.scale_by(
                self.image,
                self.scale
            )

            POS_SCALE = (
                1920 / self.game.SCREEN_SIZE[0],
                1080 / self.game.SCREEN_SIZE[1]
            )

            pos = (
                (self.game.SCREEN_SIZE[0] // 2 + self.pos[0]) * POS_SCALE[0],
                (self.game.SCREEN_SIZE[1] // 2 + self.pos[1]) * POS_SCALE[1]
            )

            self.rect = image.get_rect(center=pos)
            self.game.screen.blit(image, self.rect)

        if self.config.get("text"):
            self.displayText()

        if self.config.get("label"):
            self.displayLabel()
