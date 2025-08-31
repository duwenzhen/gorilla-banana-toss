import pygame
from ..game.settings import *


class Gorilla(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((GORILLA_WIDTH, GORILLA_HEIGHT))
        self.create_gorilla_sprite()
        self.rect = self.image.get_rect()
        self.rect.centerx = SCREEN_WIDTH // 2
        self.rect.y = GORILLA_Y
        self.speed = GORILLA_SPEED
    
    def create_gorilla_sprite(self):
        # Create a detailed gorilla sprite
        self.image.fill(COLORS['BROWN'])
        
        # Gorilla body (darker brown)
        dark_brown = (101, 67, 33)
        pygame.draw.ellipse(self.image, dark_brown, (10, 5, 80, 10))
        
        # Gorilla arms/hands
        hand_color = (139, 90, 43)
        pygame.draw.circle(self.image, hand_color, (15, 10), 8)  # Left hand
        pygame.draw.circle(self.image, hand_color, (85, 10), 8)  # Right hand
        
        # Gorilla face features
        pygame.draw.ellipse(self.image, (160, 120, 80), (35, 2, 30, 8))  # Face
        pygame.draw.circle(self.image, COLORS['BLACK'], (42, 4), 2)  # Left eye
        pygame.draw.circle(self.image, COLORS['BLACK'], (58, 4), 2)  # Right eye
        pygame.draw.ellipse(self.image, COLORS['BLACK'], (47, 6, 6, 2))  # Mouth
    
    def move_left(self):
        self.rect.x -= self.speed
        if self.rect.left < 0:
            self.rect.left = 0
    
    def move_right(self):
        self.rect.x += self.speed
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
    
    def update(self):
        pass