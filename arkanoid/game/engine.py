import pygame
import sys
import random
from .settings import *
from ..entities.gorilla import Gorilla
from ..entities.banana import Banana
from ..entities.tourist import Tourist


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Gorilla's Banana Toss")
        self.clock = pygame.time.Clock()
        self.running = True
        self.score = 0
        self.lives = 3
        self.last_tourist_add_time = pygame.time.get_ticks()
        self.last_tourist_move_time = pygame.time.get_ticks()
        
        self.gorilla = Gorilla()
        self.banana = Banana()
        self.tourists = pygame.sprite.Group()
        self.all_sprites = pygame.sprite.Group()
        
        self.all_sprites.add(self.gorilla)
        self.all_sprites.add(self.banana)
        
        self.create_tourists()
    
    def draw_zoo_background(self):
        # Sky gradient
        for y in range(0, SCREEN_HEIGHT // 3):
            color_ratio = y / (SCREEN_HEIGHT // 3)
            r = int(135 + (255 - 135) * color_ratio)
            g = int(206 + (255 - 206) * color_ratio)
            b = int(235 + (255 - 235) * color_ratio)
            pygame.draw.line(self.screen, (r, g, b), (0, y), (SCREEN_WIDTH, y))
        
        # Ground
        pygame.draw.rect(self.screen, COLORS['LIGHT_GREEN'], 
                        (0, SCREEN_HEIGHT // 3, SCREEN_WIDTH, SCREEN_HEIGHT * 2 // 3))
        
        # Trees in background
        for i in range(0, SCREEN_WIDTH, 120):
            # Tree trunk
            pygame.draw.rect(self.screen, COLORS['TREE_BROWN'], 
                           (i + 50, SCREEN_HEIGHT // 3 - 40, 20, 40))
            # Tree leaves
            pygame.draw.circle(self.screen, COLORS['JUNGLE_GREEN'], 
                             (i + 60, SCREEN_HEIGHT // 3 - 50), 25)
        
        # Zoo fence at bottom
        fence_y = GORILLA_Y + 40
        for x in range(0, SCREEN_WIDTH, 30):
            pygame.draw.line(self.screen, COLORS['BROWN'], (x, fence_y), (x, fence_y + 20), 3)
        pygame.draw.line(self.screen, COLORS['BROWN'], (0, fence_y + 10), (SCREEN_WIDTH, fence_y + 10), 2)
        
    def create_tourists(self):
        for row in range(TOURIST_ROWS):
            for col in range(TOURIST_COLS):
                x = col * (TOURIST_WIDTH + TOURIST_PADDING) + TOURIST_PADDING
                y = row * (TOURIST_HEIGHT + TOURIST_PADDING) + TOURIST_OFFSET_TOP
                color = TOURIST_COLORS[row % len(TOURIST_COLORS)]
                tourist = Tourist(x, y, color)
                self.tourists.add(tourist)
                self.all_sprites.add(tourist)
    
    def add_new_tourist_row(self):
        # Add a new row at the top
        for col in range(TOURIST_COLS):
            x = col * (TOURIST_WIDTH + TOURIST_PADDING) + TOURIST_PADDING
            y = TOURIST_OFFSET_TOP - (TOURIST_HEIGHT + TOURIST_PADDING)
            color = random.choice(TOURIST_COLORS)
            tourist = Tourist(x, y, color)
            self.tourists.add(tourist)
            self.all_sprites.add(tourist)
    
    def move_tourists_down(self):
        for tourist in self.tourists:
            tourist.rect.y += TOURIST_MOVE_DOWN_SPEED
            # Check if tourists reached the gorilla (game over condition)
            if tourist.rect.bottom >= GORILLA_Y:
                self.game_over()
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not self.banana.active:
                    # Launch with a slight random angle for variety
                    angle_x = random.randint(-2, 2)
                    self.banana.launch(self.gorilla.rect.centerx, self.gorilla.rect.top, angle_x)
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.gorilla.move_left()
        if keys[pygame.K_RIGHT]:
            self.gorilla.move_right()
    
    def update(self):
        self.all_sprites.update()
        
        current_time = pygame.time.get_ticks()
        
        # Add new tourist row periodically
        if current_time - self.last_tourist_add_time > TOURIST_ADD_INTERVAL * 1000:
            self.add_new_tourist_row()
            self.last_tourist_add_time = current_time
        
        # Move tourists down periodically
        if current_time - self.last_tourist_move_time > TOURIST_MOVE_INTERVAL * 1000:
            self.move_tourists_down()
            self.last_tourist_move_time = current_time
        
        # Check banana collision with tourists
        hit_tourists = pygame.sprite.spritecollide(self.banana, self.tourists, True)
        if hit_tourists:
            # More realistic collision - bounce based on which side was hit
            for tourist in hit_tourists:
                # Determine collision side based on banana position relative to tourist
                banana_center_x = self.banana.rect.centerx
                banana_center_y = self.banana.rect.centery
                tourist_center_x = tourist.rect.centerx
                tourist_center_y = tourist.rect.centery
                
                # Calculate collision direction
                dx = banana_center_x - tourist_center_x
                dy = banana_center_y - tourist_center_y
                
                # Bounce based on collision angle
                if abs(dx) > abs(dy):
                    # Hit from side
                    self.banana.bounce_x()
                else:
                    # Hit from top/bottom
                    self.banana.bounce_y()
                    
            self.score += len(hit_tourists) * 10
        
        # Check banana collision with gorilla
        if pygame.sprite.collide_rect(self.banana, self.gorilla) and self.banana.vel_y > 0:
            # Calculate bounce angle based on where banana hits the paddle
            hit_pos = (self.banana.rect.centerx - self.gorilla.rect.centerx) / (GORILLA_WIDTH / 2)
            # Clamp hit_pos between -1 and 1
            hit_pos = max(-1, min(1, hit_pos))
            
            # Set new velocity based on hit position with better physics
            max_angle = 5  # Maximum horizontal speed
            self.banana.vel_x = hit_pos * max_angle
            
            # Ensure minimum vertical speed after bounce
            self.banana.bounce_y()
            if abs(self.banana.vel_y) < 4:
                self.banana.vel_y = -4  # Always bounce up with good speed
        
        # Check if banana goes off bottom
        if self.banana.rect.top > SCREEN_HEIGHT:
            self.lives -= 1
            self.banana.reset()
            if self.lives <= 0:
                self.game_over()
        
        # Win condition is now survival-based rather than clearing all tourists
        # You win by surviving and getting a high score
    
    def game_over(self):
        print(f"Game Over! Final Score: {self.score}")
        self.running = False
    
    def victory(self):
        print(f"Victory! Score: {self.score}")
        self.running = False
    
    def draw(self):
        # Draw zoo background
        self.draw_zoo_background()
        
        # Draw gorilla and tourists
        self.screen.blit(self.gorilla.image, self.gorilla.rect)
        self.tourists.draw(self.screen)
        
        # Only draw banana if active
        if self.banana.active:
            self.screen.blit(self.banana.image, self.banana.rect)
        
        # Draw UI
        font = pygame.font.Font(None, 36)
        small_font = pygame.font.Font(None, 24)
        score_text = font.render(f"Score: {self.score}", True, COLORS['WHITE'])
        lives_text = font.render(f"Lives: {self.lives}", True, COLORS['WHITE'])
        instructions_text = small_font.render("SPACE to launch, Arrow keys to move", True, COLORS['WHITE'])
        
        self.screen.blit(score_text, (10, 10))
        self.screen.blit(lives_text, (10, 50))
        self.screen.blit(instructions_text, (10, SCREEN_HEIGHT - 25))
        
        pygame.display.flip()
    
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()