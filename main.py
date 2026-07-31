import pygame
import os

pygame.font.init()

WIDTH, HEIGHT = 900,500
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Alien Game!")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

BORDER = pygame.Rect(WIDTH// 2 - 5, 0, 10, HEIGHT)

HEALTH_FONT = pygame.font.SysFont('comicsans', 40)
WINNER_FONT = pygame.font.SysFont('comicsans', 100)

FPS = 60
VEL = 5
BULLET_VEL = 7
SPACESHIP_WIDTH, SPACESHIP_HEIGHT = 55, 40

RED_HIT = pygame.USEREVENT + 2
BLUE_HIT = pygame.EVENT + 1

RED_SPACESHIP_IMAGE = pygame.image.load(os.path.join('Assets', 'redi.png'))
BLUE_SPACESHIP_IMAGE = pygame.image.load(os.path.join('Assets', 'bluei.png'))
SPACE_IMAGE = pygame.image.load(os.path.join('Assets', 'space.png'))

