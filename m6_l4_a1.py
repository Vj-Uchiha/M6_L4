import pygame
from pathlib import Path
import random

MOVEMENT_SPEED = 5
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FONT_SIZE = 36

pygame.init()


class Sprite(pygame.sprite.Sprite):
    def __init__(self,colour, height, width):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(pygame.color.Color("dodgeblue"))
        pygame.draw.rect(self.image, colour, pygame.Rect(0, 0, width, height))
        self.rect = self.image.get_rect()

    def move(self, x_change, y_change):
        self.rect.x += max(min(self.rect.x + x_change,SCREEN_WIDTH - self.rect.width), 0) 
        self.rect.y += max(min(self.rect.y + y_change, SCREEN_HEIGHT - self.rect.height), 0)

font = pygame.font.SysFont("Times New Roman", FONT_SIZE)
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Sprite Collision")

image_path = "images/sprite.png"
bg_path = Path("images/bg.png")

if bg_path.exists():
    image_load= pygame.image.load(str(bg_path))
    background_image=pygame.transform.scale(image_load,(SCREEN_WIDTH,SCREEN_HEIGHT))

else:
    background_image = pygame.surface(SCREEN_WIDTH, SCREEN_HEIGHT)
    background_image.fill(pygame.Color("Red"))

sp_image = pygame.image.load(image_path).convert_alpha
sp_image = pygame.transform.scale(sp_image,(50,50))
