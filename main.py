import sys

import pygame
from Demos.mmapfile_demo import offset
from keyboard import KEY_DOWN
from pygame import MOUSEBUTTONUP, MOUSEBUTTONDOWN
import ui
from ui import*
pygame.init()




running=True
while running:
    screen.fill(background_color)
    draw_ludo_box()
    draw_menu()
    draw_tokens()

    for event in pygame.event.get():
        if event==MOUSEBUTTONDOWN:
            pass
        if event==MOUSEBUTTONUP:
            mx, my = event.pos
            pass
        if event==KEY_DOWN:
            pass

        if event==pygame.QUIT:
            running=False
    pygame.display.flip()

pygame.quit()
sys.exit()