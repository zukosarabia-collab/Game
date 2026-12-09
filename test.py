import pygame
import random

pygame.init()

WIDTH = 700
HEIGHT = 700

BACKGROUND = (100, 30, 100)
AREA = (255, 255, 210)
BORDER = (5, 0, 0)

SNAKE = (250, 250, 0)
snake_x = 100
snake_y = 100
SIZE = 20

ITEM = (0, 210, 255)
items = []

GAME_OVER = (240, 0, 0)

clock = pygame.time.Clock()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Survival")

game = True

while game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                snake_y += 20

            elif event.key == pygame.K_RIGHT:
                snake_x += 20

            elif event.key == pygame.K_LEFT:
                snake_x -= 30

            elif event.key == pygame.K_UP:
                snake_y -= 20

    snake_x += 20

    snake_rect = pygame.Rect(snake_x, snake_y, SIZE, SIZE)

    if random.randint(1, 3) == 1:
        items.append([50, random.randint(50, 630), 20, random.randint(20, 100)])

    screen.fill(BACKGROUND)

    pygame.draw.rect(screen, AREA, (50, 50, 600, 600))

    pygame.draw.rect(screen, BORDER, (50, 50, 600, 600), 3)

    pygame.draw.rect(screen, SNAKE, (snake_x, snake_y, SIZE, SIZE))

    for item in items:
        item[0] += 20
        item_rect = pygame.Rect(item[0], item[1], item[2], 20)

        if snake_rect.colliderect(item_rect):
            pygame.draw.rect(screen, GAME_OVER, (100, 100, 500, 500))
            pygame.display.set_caption("Game Over")

        pygame.draw.rect(screen, ITEM, (item[0], item[1], item[2], 20))

    pygame.display.flip()

    clock.tick(4)

pygame.quit()