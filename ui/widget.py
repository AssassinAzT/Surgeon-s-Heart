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

        self.transform = {
            "scaled": False,
            "hover": False,
            "original_scale": self.config["scale"],
            "target_scale": self.config["scale"]
        }

        if "image" in config:
            self.image = self.game.asset_manager.get_image(
                config["image"]
            )

        self.pos = config.get("pos", [0, 0])
        self.scale = config.get("scale", 1)

    def handle_event(self, event):
        if event.type == pg.MOUSEBUTTONUP and event.button == 1:
            action = self.config.get("action", {}).get("onclick")

            if self.rect and self.rect.collidepoint(event.pos):
                if action:
                    self.active("onclick")

        if hasattr(event, "pos"):
            if self.rect and self.rect.collidepoint(event.pos):
                self.game.animation_manager.hover(self)  
            else:
                self.game.animation_manager.leave(self)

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

    def displayTitle(self):
        text_content = self.config["title"]

        font = pg.font.Font(
            str(
                Path(__file__).parent.parent
                / "assets" / "font" / (text_content["font"] + ".ttf")
            ),
            text_content["size"]
        )

        text_ctx = self.game.language_manager.t(
            text_content["content"]
        )

        suffix = text_content.get("suffix", "")
        prefix = text_content.get("prefix", "")

        text = font.render(
            prefix + str(text_ctx) + suffix,
            True,
            text_content["color"],
            [30,30,30]
        )

        mouse_x, mouse_y = pg.mouse.get_pos()

        text_rect = text.get_rect()

        # Position tooltip slightly away from cursor
        text_rect.topleft = (mouse_x - 0, mouse_y - 30)

        self.game.screen.blit(text, text_rect)

    def displayText(self):
        text_content = self.config["text"]

        font = pg.font.Font(
            str(
                Path(__file__).parent.parent
                / "assets" / "font" / (text_content["font"] + ".ttf")
            ),
            text_content["size"]
        )

        bind = False
        try:
            bind = self.config["bind"]
        except:
            pass

        text_ctx = ""
        if not bind:
            text_ctx: str = self.game.language_manager.t(text_content["content"])
        else: #^ RETRIEVE NEEDED DATA FROM SET MANAGER
            payload = {
                "from": bind.get("from"),
                "item": bind.get("get")
            }


            result = getattr(self.game, bind.get("manager")).getData(payload)
            text_ctx = result.get("value")


        sufix = text_content.get("suffix") if text_content.get("suffix") else ""
        prefix = text_content.get("prefix") if text_content.get("prefix") else ""

        text = font.render(
            prefix+str(text_ctx)+sufix,
            True,
            text_content["color"]
        )

        POS_SCALE = (
            self.game.SCREEN_SIZE[0] / 1920,
            self.game.SCREEN_SIZE[1] / 1080
        )

        pos = (
            (self.game.SCREEN_SIZE[0] // 2 + self.pos[0]) * POS_SCALE[0],
            (self.game.SCREEN_SIZE[1] // 2 + self.pos[1]) * POS_SCALE[1]
        )

        text_rect = text.get_rect()
    
        setattr(text_rect, text_content.get("align"), pos)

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

        text_ctx = ""
        if not text_content.get("bind"):
            text_ctx: str = self.game.language_manager.t(text_content["content"])
        else: #^ RETRIEVE NEEDED DATA FROM SET MANAGER
            bind = text_content.get("bind")

            payload = {
                "from": bind.get("from"),
                "item": bind.get("get")
            }


            result = getattr(self.game, bind.get("manager")).getData(payload)
            text_ctx = result.get("value")


        sufix = text_content.get("suffix") if text_content.get("suffix") else ""
        prefix = text_content.get("prefix") if text_content.get("prefix") else ""

        text = font.render(
            prefix+str(text_ctx)+sufix,
            True,
            text_content["color"]
        )

        POS_SCALE = (
            self.game.SCREEN_SIZE[0] / 1920,
            self.game.SCREEN_SIZE[1] / 1080
        )

        pos = (
            (self.game.SCREEN_SIZE[0] // 2 + self.pos[0] + self.image.get_size()[0] + text_content["offset"]) * POS_SCALE[0], #type: ignore
            (self.game.SCREEN_SIZE[1] // 2 + self.pos[1] - text.get_rect()[3]/2) * POS_SCALE[1]
        )

        text_rect = text.get_rect()
        setattr(text_rect, text_content.get("align"), pos)

        self.game.screen.blit(text, text_rect)



    def displayTextLines(self):
        text_lines_contents = self.config.get("texts")

        for text_line in text_lines_contents:
            font = pg.font.Font(
                str(
                    Path(__file__).parent.parent
                    / "assets" / "font" / (text_line["font"] + ".ttf")
                ),
                text_line["size"]
            )

            text_content = ""
            if not text_line.get("bind"):
                text_content: str = self.game.language_manager.t(text_line["content"])
            else: #^ RETRIEVE NEEDED DATA FROM SET MANAGER
                bind = text_line.get("bind")

                payload = {
                    "from": bind.get("from"),
                    "item": bind.get("get")
                }

                result = getattr(self.game, bind.get("manager")).getData(payload)
                text_content = result.get("value")

    
            sufix = text_line.get("suffix") if text_line.get("suffix") else ""
            prefix = text_line.get("prefix") if text_line.get("prefix") else ""
    
            text = font.render(
                prefix+str(text_content)+sufix,
                True,
                text_line["color"]
            )
    
            POS_SCALE = (
                self.game.SCREEN_SIZE[0] / 1920,
                self.game.SCREEN_SIZE[1] / 1080
            )
    
            pos = (
                (self.game.SCREEN_SIZE[0] // 2 + self.pos[0] + self.image.get_size()[0] + text_line["offset"][0]) * POS_SCALE[0], #type: ignore
                (self.game.SCREEN_SIZE[1] // 2 + self.pos[1] - text.get_rect()[3]/2 + text_line["offset"][1]) * POS_SCALE[1]
            )
    
            text_rect = text.get_rect()
            setattr(text_rect, text_line.get("align"), pos)

            self.game.screen.blit(text, text_rect)
            

    def draw(self):
        if self.image is not None:
            image = pg.transform.scale_by(self.image, self.scale)

            POS_SCALE = (
                self.game.SCREEN_SIZE[0] / 1920,
                self.game.SCREEN_SIZE[1] / 1080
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

        if self.config.get("texts"):
            self.displayTextLines()

        if self.transform.get("hover") and self.config.get("title"):
            self.displayTitle()


    def update_anim(self, dt):
        

        if self.image is None:
            return

        mouse_pos = pg.mouse.get_pos()

        if self.rect and self.rect.collidepoint(mouse_pos):
            if pg.mouse.get_pressed()[0]:
                self.game.animation_manager.active(self)
            else:
                self.game.animation_manager.hover(self)
        else:
            self.game.animation_manager.leave(self)

        self.game.animation_manager.update(self, dt)

        print(self.id, self.transform["hover"], self.rect)