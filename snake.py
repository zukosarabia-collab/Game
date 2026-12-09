import pygame

pygame.init()

# Window dimensions
WIDTH = 600
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors (RGB)
BACKGROUND = (30, 10, 30)
PLAY_AREA = (210, 210, 250)
BORDER = (255, 255, 255)

# Game loop
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Draw background
    screen.fill(BACKGROUND)

    # Draw playable area
    pygame.draw.rect(screen, PLAY_AREA, (40, 40, 520, 520))

    # Draw border
    pygame.draw.rect(screen, BORDER, (40, 40, 520, 520),9)

    pygame.display.flip()

pygame.quit()