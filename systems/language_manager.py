class LanguageManager:
    def __init__(self, game) -> None:
        self.game = game
        self.language = "EN"

        self.translations = game.config.get("languages")

    def t(self, ctx):
        try:
            return self.translations[self.language][ctx]
        except:
            return self.translations["EN"][ctx]

    def changeLanguage(self):
        langs = list(self.translations.keys())

        index = langs.index(self.language)
        if index+1 > len(langs)-1:
            self.language=langs[0]
        else:
            self.language=langs[index+1]