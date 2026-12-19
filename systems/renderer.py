from pathlib import Path
import pygame as pg

class Renderer:
    def __init__(self, game):
        self.game = game
        self.screen = game.screen

    def draw_scene_images(self, scene_name):
        images = self.game.config.get("images")
        scene_images = images["scenes"].get(scene_name, [])

        for image_data in scene_images:
            image = self.game.asset_manager.get_image(image_data["id"])

            image = pg.transform.scale_by(image, image_data["scale"])
            pos = (int(self.game.SCREEN_SIZE[0]/2)+image_data["position"][0], int(self.game.SCREEN_SIZE[1]/2)+image_data["position"][1])

            # Tutaj docelowo obliczysz pozycję i skalę
            self.screen.blit(
                image,
                image.get_rect(center=pos)
            )

    def draw_scene_texts(self, scene_name):
        texts = self.game.config.get("texts")
        scene_texts = texts.get(scene_name, [])

        for text_data in scene_texts:
            font_path = (
                Path(__file__).parent.parent
                / "assets" / "font"
                / (text_data["font"]["font"] + ".ttf")
            )
            font = pg.font.Font(str(font_path), text_data["font"]["size"])
            text = font.render(self.game.language_manager.t(text_data.get('content')), True, text_data["font"]["color"])

            POS_SCALE = (
                1920 / self.game.SCREEN_SIZE[0],
                1080 / self.game.SCREEN_SIZE[1]
            )

            pos = (
                (int(self.game.SCREEN_SIZE[0]/2)+text_data["position"][0]) * POS_SCALE[0], 
                (int(self.game.SCREEN_SIZE[1]/2)+text_data["position"][1]) * POS_SCALE[1]
            )

            self.screen.blit(
                text,
                text.get_rect(topleft=pos)
            )
