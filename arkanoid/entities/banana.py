import pygame
from ..game.settings import *


class Banana(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((BANANA_SIZE, BANANA_SIZE), pygame.SRCALPHA)
        self.create_banana_sprite()
        self.rect = self.image.get_rect()
        self.reset()
    
    def create_banana_sprite(self):
        # Create a banana peel sprite
        banana_yellow = (255, 255, 0)
        banana_brown = (139, 115, 85)
        banana_dark = (205, 205, 0)
        
        # Banana peel shape (curved pieces)
        points = [
            (2, 8), (4, 2), (6, 1), (8, 3), (10, 8), (8, 10), (6, 11), (4, 10)
        ]
        pygame.draw.polygon(self.image, banana_yellow, points)
        
        # Add peel segments
        pygame.draw.arc(self.image, banana_brown, (1, 1, 4, 8), 0, 1.5, 1)
        pygame.draw.arc(self.image, banana_brown, (7, 1, 4, 8), 1.5, 3.14, 1)
        pygame.draw.arc(self.image, banana_brown, (3, 6, 6, 5), 3.14, 4.7, 1)
        
        # Add some texture dots
        pygame.draw.circle(self.image, banana_dark, (4, 4), 1)
        pygame.draw.circle(self.image, banana_dark, (8, 6), 1)
        
    def reset(self):
        self.rect.centerx = SCREEN_WIDTH // 2
        self.rect.centery = GORILLA_Y - 20
        self.vel_x = 0
        self.vel_y = 0
        self.active = False
    
    def launch(self, x, y, angle_x=0):
        self.rect.centerx = x
        self.rect.centery = y
        self.vel_x = angle_x
        self.vel_y = -BANANA_SPEED
        self.active = True
    
    def bounce_x(self):
        self.vel_x = -self.vel_x
    
    def bounce_y(self):
        self.vel_y = -self.vel_y
    
    def update(self):
        if self.active:
            self.rect.x += self.vel_x
            self.rect.y += self.vel_y
            
            # Bounce off walls - maintain energy better
            if self.rect.left <= 0:
                self.bounce_x()
                self.rect.left = 0
                # Add slight speed to prevent getting stuck
                if abs(self.vel_x) < 2:
                    self.vel_x = 2 if self.vel_x >= 0 else -2
                    
            elif self.rect.right >= SCREEN_WIDTH:
                self.bounce_x()
                self.rect.right = SCREEN_WIDTH
                # Add slight speed to prevent getting stuck
                if abs(self.vel_x) < 2:
                    self.vel_x = 2 if self.vel_x >= 0 else -2
            
            # Bounce off top
            if self.rect.top <= 0:
                self.bounce_y()
                self.rect.top = 0
                # Maintain minimum vertical speed
                if abs(self.vel_y) < 3:
                    self.vel_y = 3 if self.vel_y >= 0 else -3