import pygame
from pathlib import Path


class AssetManager:
    def __init__(self, game):
        self.game = game

        self.assets_path = Path(__file__).parent.parent / "assets"

        self.images = {}
        self.sounds = {}
        self.fonts = {}

        self.load_images()

    def load_images(self):
        images_config = self.game.config.get("images")["assets"]

        for image_id, filename in images_config.items():
            path = self.assets_path / "images" / filename

            image = pygame.image.load(path).convert_alpha()

            self.images[image_id] = image

    def get_image(self, image_id):
        image = self.images.get(image_id)

        if image is None:
            raise ValueError(f"Image '{image_id}' not found in AssetManager!")

        return image

    def get_sound(self, sound_id):
        return self.sounds.get(sound_id)

    def get_font(self, font_id):
        return self.fonts.get(font_id)