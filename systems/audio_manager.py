import pygame as pg
import os

class AudioManager:
    def __init__(self, game) -> None:
        self.game = game

        self.play_sounds = True
        self.play_music = True

        self.last_song = None
        self.is_playing_music = False

        pg.mixer.init()

    def checkSettings(self):
        if not self.play_music: 
            pg.mixer.music.stop()
            self.is_playing_music = False
        elif not self.is_playing_music: self.playMusic()

    def playMusic(self, loops=-1):
        if self.play_music:
            pg.mixer.music.play(loops)
            self.is_playing_music = True

    def loadMusicTrack(self, track):
        pg.mixer.music.load(os.path.join('assets', 'sounds', 'music', track)+'.mp3')

    def loadAndPlay(self, track, loops=-1):
        if self.play_music:
            pg.mixer.music.load(os.path.join('assets', 'sounds', 'music', track)+'.mp3')
            pg.mixer.music.play(loops)

    def playSound(self, sfx):
        if self.play_sounds:
            pg.mixer.Sound(os.path.join('assets', 'sounds', 'sfx', sfx)+'.mp3').play()