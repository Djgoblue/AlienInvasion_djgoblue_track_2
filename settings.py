# """
# Alien Invasion
# Author: Daniel Joo
# Purpose: Defines the Settings class, which stores all configurable settings for the Alien Invasion game.
# Starter Code: Based on the Alien Invasion tutorial code from Gabriel Walters at https://github.com/RedBeard41/alien_Invasion_starter.
# Date: August 2, 2026
# """
# from pathlib import Path
# class Settings:
#     """Stores all configurable settings for the Alien Invasion game"""
#     def __init__(self):
#         """Initialize all default game settings and assets."""
#         self.name: str = 'Alien Invasion - Track 2'
#         self.screen_w = 1200
#         self.screen_h = 800
#         self.FPS = 60

#         self.base_path = Path(__file__).resolve().parent
#         self.assets_path = self.base_path / 'Assets'

#         self.bg_file = self.assets_path / 'images' / 'earth.jpg'
#         self.difficulty_scale = 1.1
#         self.scores_file = self.assets_path / 'file' / 'scores.json'

#         self.ship_file = self.assets_path / 'images' / 'spaceship.png'
#         self.ship_w = 40
#         self.ship_h = 60

#         self.bullet_file = self.assets_path / 'images' / 'laserBullet.png'
#         self.laser_sound = self.assets_path / 'sound' / 'laser.mp3'
#         self.impact_sound = self.assets_path / 'sound' / 'impactSound.mp3'

        self.alien_file = self.assets_path / 'images' / 'Alien_2_Enlarged.png'
        self.alien_w = 40
        self.alien_h = 40
#         self.fleet_direction = 1

#         self.button_w = 200
#         self.button_h = 50
#         self.button_color= (0, 135, 50)

#         self.text_color = (255, 255, 255)
#         self.button_font_size = 48
#         self.HUD_font_size = 20
#         self.font_file = self.assets_path / 'Fonts' / 'Silkscreen' / 'Silkscreen-Bold.ttf'

#     def initialize_dynamic_settings(self):
#         """Default settings values, resets to this at the start of new game."""
#         self.ship_speed = 5
#         self.starting_ship_count = 3

#         self.bullet_w = 35
#         self.bullet_h = 50
#         self.bullet_speed = 7
#         self.bullet_amount = 5

#         self.fleet_speed = 2
#         self.fleet_drop_speed = 40
#         self.alien_points = 50

#     def increase_difficulty(self):
#         """Scale ship speed, bullet speed, and fleet speed by the difficulty factor."""
#         self.ship_speed *= self.difficulty_scale
#         self.bullet_speed *= self.difficulty_scale
#         self.fleet_speed *= self.difficulty_scale