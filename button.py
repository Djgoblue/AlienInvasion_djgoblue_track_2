"""
Alien Invasion
Author: Daniel Joo
Purpose: Defines the Button class, which represents a clickable play button in the game.
Starter Code: Based on the Alien Invasion tutorial code from Gabriel Walters at https://github.com/RedBeard41/alien_Invasion_starter.
Date: August 1, 2026
"""
import pygame

from typing import TYPE_CHECKING

if TYPE_CHECKING:
        from alien_invasion import AlienInvasion

class Button:
    """A clickable play button."""
    def __init__(self, game: 'AlienInvasion'): 
        """Create a button and its text.

        Args:
            game: The AlienInvasion game instance.
        """
        self.game = game
        self.screen = game.screen
        self.boundaries = game.screen.get_rect()
        self.settings = game.settings

        self.image = pygame.image.load(self.settings.button_file).convert_alpha()
        self.image = pygame.transform.scale(self.image,
            (self.settings.button_w, self.settings.button_h)
            ) 
        self.rect = pygame.Rect(0,0, self.settings.button_w, self.settings.button_h)
        self.rect.center = self.boundaries.center

    def draw(self):
        """Draw the button's image to the screen."""
        self.screen.blit(self.image, self.rect)

    def check_clicked(self, mouse_pos):
        """Check whether the button has been pressed.

        Args:
            mouse_pos: An (x,y) tuple representing the mouse click position.

        Returns:
            bool: True if the position is inside the button's shape.
        """
        return self.rect.collidepoint(mouse_pos)
        