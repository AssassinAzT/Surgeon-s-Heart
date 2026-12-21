
import pygame as pg
from pathlib import Path


class AudioManager:
    def __init__(self, game):
        self.game = game
        self.assets_path = Path(__file__).parent.parent / "assets"
        self.play_sounds = True
        self.play_music = False
        self.last_song = "menu_music"
        self.is_playing_music = False
        pg.mixer.init()

    def checkSettings(self):
        if not self.play_music:
            pg.mixer.music.stop()
            self.is_playing_music = False
        elif not self.is_playing_music:
            self.loadAndPlay(self.last_song)

    def playMusic(self, loops=-1):
        if self.play_music:
            pg.mixer.music.play(loops)

            self.is_playing_music = True

    def loadMusicTrack(self, track):
        path = self.assets_path / "sounds" / "music" / f"{track}.mp3"
        pg.mixer.music.load(str(path))

    def loadAndPlay(self, track, loops=-1):
        if self.play_music:
            path = self.assets_path / "sounds" / "music" / f"{track}.mp3"
            pg.mixer.music.load(str(path))
            pg.mixer.music.play(loops)

            self.last_song = track
            self.is_playing_music = True

    def playSound(self, sfx):
        if self.play_sounds:
            path = self.assets_path / "sounds" / "sfx" / f"{sfx}.mp3"
            pg.mixer.Sound(str(path)).play()
