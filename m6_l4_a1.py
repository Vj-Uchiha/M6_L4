import pygame
from pathlib import Path
import random

MOVEMENT_SPEED = 5
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FONT_SIZE = 36

pygame.init()


class Sprite(pygame.sprite.Sprite):
    def __init__(self, colour, height, width):
        super().__init__()
        self.image = pygame.Surface((width, height))
        # Fixed typo: "dodgerblue"
        self.image.fill(pygame.Color("dodgerblue"))
        pygame.draw.rect(self.image, colour, pygame.Rect(0, 0, width, height))
        self.rect = self.image.get_rect()
        
        # Attributes for autonomous random movement
        self.dx = random.choice([-3, 3])
        self.dy = random.choice([-3, 3])
        self.move_timer = 0

    def move(self, x_change, y_change):
        # Fixed bug: Changed += to = so clamping works properly
        self.rect.x = max(min(self.rect.x + x_change, SCREEN_WIDTH - self.rect.width), 0) 
        self.rect.y = max(min(self.rect.y + y_change, SCREEN_HEIGHT - self.rect.height), 0)

    def move_randomly(self):
        # Change direction randomly every 60 frames (approx. 1 second)
        self.move_timer += 1
        if self.move_timer >= 60:
            self.dx = random.choice([-3, -2, 0, 2, 3])
            self.dy = random.choice([-3, -2, 0, 2, 3])
            self.move_timer = 0

        # Move the sprite
        self.rect.x += self.dx
        self.rect.y += self.dy

        # Bounce off the screen edges so it doesn't get stuck
        if self.rect.left <= 0 or self.rect.right >= SCREEN_WIDTH:
            self.dx = -self.dx
        if self.rect.top <= 0 or self.rect.bottom >= SCREEN_HEIGHT:
            self.dy = -self.dy


font = pygame.font.SysFont("Times New Roman", FONT_SIZE)
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Sprite Collision")

image_path = Path("images/sprite.png")
bg_path = Path("images/bg.png")

if bg_path.exists():
    image_load = pygame.image.load(str(bg_path))
    background_image = pygame.transform.scale(image_load, (SCREEN_WIDTH, SCREEN_HEIGHT))
else:
    background_image = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    background_image.fill(pygame.Color("Red"))

# Creating the Sprites
all_sprites = pygame.sprite.Group()
sprite1 = Sprite(pygame.Color("green"), 50, 50)

# Safely load sprite image if it exists, otherwise keep the green square
if image_path.exists():
    sp_image = pygame.image.load(str(image_path)).convert_alpha()
    sprite1.image = pygame.transform.scale(sp_image, (50, 50))

sprite1.rect.x = random.randint(0, SCREEN_WIDTH - sprite1.rect.width) 
sprite1.rect.y = random.randint(0, SCREEN_HEIGHT - sprite1.rect.height)
all_sprites.add(sprite1)

sprite2 = Sprite(pygame.Color("blue"), 50, 50)
sprite2.rect.x = random.randint(0, SCREEN_WIDTH - sprite2.rect.width)
sprite2.rect.y = random.randint(0, SCREEN_HEIGHT - sprite2.rect.height)
all_sprites.add(sprite2)

running = True
won = False
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not won:
        keys = pygame.key.get_pressed()
        x_change = 0
        y_change = 0

        if keys[pygame.K_LEFT]:
            x_change -= MOVEMENT_SPEED
        if keys[pygame.K_RIGHT]:
            x_change += MOVEMENT_SPEED
        if keys[pygame.K_UP]:
            y_change -= MOVEMENT_SPEED
        if keys[pygame.K_DOWN]:
            y_change += MOVEMENT_SPEED

        sprite1.move(x_change, y_change)
        

        sprite2.move_randomly()

        if pygame.sprite.collide_rect(sprite1, sprite2):
            all_sprites.remove(sprite2)
            won = True

    screen.blit(background_image, (0, 0))
    all_sprites.draw(screen)

    if won:
        # Fixed tuple syntax error in font.render
        win_text = font.render("You Win!", True, pygame.Color("white"), pygame.Color("black"))
        screen.blit(win_text, (SCREEN_WIDTH // 2 - win_text.get_width() // 2, SCREEN_HEIGHT // 2 - win_text.get_height() // 2)) 

    # Fixed indentation & clock variable name so the screen updates every frame
    pygame.display.flip()
    clock.tick(90)

pygame.quit()