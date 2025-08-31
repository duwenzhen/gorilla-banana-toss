import pygame
import random
from ..game.settings import *


class Tourist(pygame.sprite.Sprite):
    def __init__(self, x, y, color):
        super().__init__()
        self.image = pygame.Surface((TOURIST_WIDTH, TOURIST_HEIGHT), pygame.SRCALPHA)
        self.tourist_type = random.choice(['regular', 'photographer', 'guide'])
        self.create_tourist_sprite(color)
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    
    def create_tourist_sprite(self, shirt_color):
        # Skin color
        skin_color = random.choice([(255, 220, 177), (194, 147, 107), (141, 85, 36), (255, 227, 159)])
        
        if self.tourist_type == 'regular':
            self.create_regular_tourist(shirt_color, skin_color)
        elif self.tourist_type == 'photographer':
            self.create_photographer(shirt_color, skin_color)
        else:  # guide
            self.create_guide(shirt_color, skin_color)
    
    def create_regular_tourist(self, shirt_color, skin_color):
        # Body (shirt)
        pygame.draw.rect(self.image, shirt_color, (15, 15, 30, 12))
        
        # Head
        pygame.draw.circle(self.image, skin_color, (30, 10), 8)
        
        # Hair
        hair_color = random.choice([(139, 69, 19), (0, 0, 0), (255, 255, 0), (165, 42, 42)])
        pygame.draw.arc(self.image, hair_color, (23, 3, 14, 10), 0, 3.14, 3)
        
        # Eyes
        pygame.draw.circle(self.image, COLORS['BLACK'], (27, 8), 1)
        pygame.draw.circle(self.image, COLORS['BLACK'], (33, 8), 1)
        
        # Legs
        pygame.draw.rect(self.image, (0, 0, 139), (20, 27, 5, 3))  # Left leg
        pygame.draw.rect(self.image, (0, 0, 139), (35, 27, 5, 3))  # Right leg
    
    def create_photographer(self, shirt_color, skin_color):
        # Body (shirt)
        pygame.draw.rect(self.image, shirt_color, (15, 15, 30, 12))
        
        # Head
        pygame.draw.circle(self.image, skin_color, (30, 10), 8)
        
        # Hat
        pygame.draw.ellipse(self.image, (139, 69, 19), (24, 2, 12, 6))
        
        # Eyes
        pygame.draw.circle(self.image, COLORS['BLACK'], (27, 8), 1)
        pygame.draw.circle(self.image, COLORS['BLACK'], (33, 8), 1)
        
        # Camera
        pygame.draw.rect(self.image, COLORS['BLACK'], (35, 12, 8, 6))
        pygame.draw.circle(self.image, (64, 64, 64), (39, 15), 3)
        
        # Camera strap
        pygame.draw.line(self.image, COLORS['BLACK'], (35, 12), (32, 8), 1)
        
        # Legs
        pygame.draw.rect(self.image, (139, 69, 19), (20, 27, 5, 3))  # Left leg
        pygame.draw.rect(self.image, (139, 69, 19), (35, 27, 5, 3))  # Right leg
    
    def create_guide(self, shirt_color, skin_color):
        # Body (shirt)
        pygame.draw.rect(self.image, shirt_color, (15, 15, 30, 12))
        
        # Head
        pygame.draw.circle(self.image, skin_color, (30, 10), 8)
        
        # Hair
        pygame.draw.arc(self.image, (139, 69, 19), (23, 3, 14, 10), 0, 3.14, 3)
        
        # Eyes
        pygame.draw.circle(self.image, COLORS['BLACK'], (27, 8), 1)
        pygame.draw.circle(self.image, COLORS['BLACK'], (33, 8), 1)
        
        # Umbrella (above head)
        pygame.draw.arc(self.image, (255, 0, 0), (20, 0, 20, 8), 0, 3.14, 2)
        pygame.draw.line(self.image, COLORS['BLACK'], (30, 4), (30, 15), 1)
        
        # Legs
        pygame.draw.rect(self.image, COLORS['BLACK'], (20, 27, 5, 3))  # Left leg
        pygame.draw.rect(self.image, COLORS['BLACK'], (35, 27, 5, 3))  # Right leg
    
    def update(self):
        pass