import pygame
import random

pygame.init()


WIDTH = 500
HEIGHT = 466

BACKGROUND = (0, 0, 0)
AREA = (255, 255, 255)
BORDER = (250, 0, 210)


window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("TictTacToe")

game = True

while game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False

    window.fill(BACKGROUND)

    pygame.draw.rect(window, AREA, (10, 10, 480, 480))

    pygame.draw.rect(window, BORDER, (10, 10, 480, 480), 2)

    pygame.draw.rect(window, BORDER, (10, 10, 150, 150), 2)

    pygame.draw.rect(window, BORDER, (162, 10, 160, 150), 2)

    pygame.draw.rect(window, BORDER, (324, 10, 165, 150), 2)





    pygame.draw.rect(window, BORDER, (10, 163, 150, 150), 2)

    pygame.draw.rect(window, BORDER, (162, 163, 160, 150), 2)

    pygame.draw.rect(window, BORDER, (324, 163, 165, 150), 2)



    pygame.draw.rect(window, BORDER, (10, 316, 150, 150), 2)

    pygame.draw.rect(window, BORDER, (162, 316, 160, 150), 2)

    pygame.draw.rect(window, BORDER, (324, 316, 165, 150), 2)

    pygame.display.flip()

pygame.quit()