import pygame
import random

pygame.init()


WIDTH = 500
HEIGHT = 466

BACKGROUND = (0, 0, 0)
AREA = (255, 255, 255)
BORDER = (250, 0, 210)

# ADDED: color for the X, and how far the X stays away from the box edges
X_COLOR = (0, 0, 0)
PADDING = 30

window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("TictTacToe")

# ADDED: one Rect per square, using your exact numbers, row by row (index 0 = top-left, 8 = bottom-right)
rects = [
    pygame.Rect(10, 10, 150, 150),   pygame.Rect(162, 10, 160, 150),   pygame.Rect(324, 10, 165, 150),
    pygame.Rect(10, 163, 150, 150),  pygame.Rect(162, 163, 160, 150),  pygame.Rect(324, 163, 165, 150),
    pygame.Rect(10, 316, 150, 150),  pygame.Rect(162, 316, 160, 150),  pygame.Rect(324, 316, 165, 150),
]

# ADDED: memory of the board, 9 slots, None = empty. Same order as rects
board = [None] * 9

game = True

while game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False

        # ADDED: runs when any mouse button is pressed
        if event.type == pygame.MOUSEBUTTONDOWN:
            # ADDED: check every square to see which one contains the click position
            for i, rect in enumerate(rects):
                if rect.collidepoint(event.pos):
                    # ADDED: only place an X if the square is still empty
                    if board[i] is None:
                        board[i] = "X"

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

    # ADDED: redraw every X each frame (the screen is cleared every frame, so we must redraw)
    for i, rect in enumerate(rects):
        if board[i] == "X":
            # line from top-left corner to bottom-right corner (shrunk by PADDING)
            pygame.draw.line(window, X_COLOR,
                             (rect.left + PADDING, rect.top + PADDING),
                             (rect.right - PADDING, rect.bottom - PADDING), 5)
            # line from top-right corner to bottom-left corner
            pygame.draw.line(window, X_COLOR,
                             (rect.right - PADDING, rect.top + PADDING),
                             (rect.left + PADDING, rect.bottom - PADDING), 5)

    pygame.display.flip()

pygame.quit()