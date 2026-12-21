class AnimationManager:
    def __init__(self, game):
        self.game = game

        self.scale_factor = 1.05
        self.press_factor = 0.95

    def hover(self, obj):
        obj.transform["hover"] = True
        obj.transform["target_scale"] = obj.transform["original_scale"] * self.scale_factor

    def leave(self, obj):
        obj.transform["hover"] = False
        obj.transform["target_scale"] = obj.transform["original_scale"]

    def active(self, obj):
        obj.transform["hover"] = True
        obj.transform["target_scale"] = obj.transform["original_scale"] * self.press_factor

    def update(self, obj, dt):
        current = obj.scale
        target = obj.transform["target_scale"]

        speed = 15
        current += (target - current) * min(speed * dt, 1)

        obj.scale = current
        obj.config["scale"] = current


    def fadeIn(self, obj, speed):
        pass

    def fadeOut(self, obj, speed):
        pass

    def screenChange(self, speed=3):
        pass