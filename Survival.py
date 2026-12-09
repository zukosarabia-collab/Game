import pygame
import random

pygame.init()

WIDTH = 700
HEIGHT = 700

BACKGROUND = (100, 30, 100)
AREA = (255, 255, 210)
BORDER = (5, 0, 0)

SNAKE = (250, 250, 0)
snake_x = 350
snake_y = 250
SIZE = 20

ITEM = (0, 210, 255)
items = []

GAME_OVER = (240, 0, 0)
TEXT = (255, 255, 255)
game_over = False

font = pygame.font.SysFont(None, 80)

clock = pygame.time.Clock()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Survival")

game = True

while game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False

        if event.type == pygame.KEYDOWN and not game_over:
            if event.key == pygame.K_DOWN:
                snake_y += 20

            elif event.key == pygame.K_RIGHT:
                snake_x += 20

            elif event.key == pygame.K_LEFT:
                snake_x -= 30

            #ADDED: TELEPORT/BOOST
            elif event.key == pygame.K_a:
                snake_x -= 110

            elif event.key == pygame.K_UP:
                snake_y -= 20

    if not game_over:
        snake_x += 8

        snake_rect = pygame.Rect(snake_x, snake_y, SIZE, SIZE)

        if random.randint(1, 3) == 1:
            items.append([50, random.randint(50, 550), 20, random.randint(20, 100)])

        screen.fill(BACKGROUND)

        pygame.draw.rect(screen, AREA, (50, 50, 600, 600))

        pygame.draw.rect(screen, BORDER, (50, 50, 600, 600), 3)

        pygame.draw.rect(screen, SNAKE, (snake_x, snake_y, SIZE * 3, SIZE))

        for item in items:
            item[0] += 20
            item_rect = pygame.Rect(item[0], item[1], item[2], item[3])

            if snake_rect.colliderect(item_rect):
                game_over = True
                pygame.display.set_caption("Game Over")
                

            pygame.draw.rect(screen, ITEM, (item[0], item[1], item[2], item[3]))

    else:
        screen.fill(BACKGROUND)

        pygame.draw.rect(screen, GAME_OVER, (100, 100, 500, 500))

        text = font.render("Game Over", True, TEXT)
        text_rect = text.get_rect(center=(350, 350))
        screen.blit(text, text_rect)
    

    pygame.display.flip()

    clock.tick(15)

pygame.quit()