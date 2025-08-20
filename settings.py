import pygame
import sys

pygame.init()
screen = pygame.display.set_mode((400, 400))
pygame.display.set_caption("Blit Stars")
clock = pygame.time.Clock()

# Set up font
font = pygame.font.SysFont("consolas", 24, bold=True)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

def draw_triangle():
    for i in range(1, 10):          # rows
        stars = "*" * i             # build the string of stars
        text_surface = font.render(stars, True, WHITE)
        screen.blit(text_surface, (50, 30 + i*25))  # x=50, y offset per row

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill(BLACK)

    draw_triangle()

    pygame.display.flip()
    clock.tick(30)
