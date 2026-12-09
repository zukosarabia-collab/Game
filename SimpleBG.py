import pygame
import random

pygame.init()

screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Background")

start = True

while start:
    for event in pygame.event.get():
        if event.type == pygame.QUIT():
            start = False

    