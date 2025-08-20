import pygame
import sys





background_color=(90, 90, 20)
menu_items=["Play online","Play Engines"]
pygame.display.set_caption("ludo")
width,height=1200, 800
screen=pygame.display.set_mode((width,height))





def draw_ludo_box():





    pygame.draw.rect(screen, (0, 0 ,0), pygame.Rect(50, 50, 700, 700), 700)

    pygame.draw.rect(screen, (190, 190 ,190), pygame.Rect(55, 55, 690, 690), 700)






    pygame.draw.polygon(screen,(190, 0, 0),((101.67,330),(148.34, 330),(148.34, 376.67),(330,376.67),(330,330),(400, 400),(330,470),(330, 423.34),(101.67, 423.34)))
    pygame.draw.polygon(screen, (0, 190, 0), ((330, 330),(376.67,330), (376.67,101.67), (470, 101.67),(470,148.34),(423.34, 148.34), (423.34, 330), (470,330), (400, 400)))
    pygame.draw.polygon(screen, (150, 150, 0), ((470, 330), (470,376.67), (703.33, 376.67), (703.33, 470),(656.66,470),(656.66, 423.34), (470, 423.34),(470, 423.34), (470, 470), (400, 400)))
    pygame.draw.polygon(screen, (0, 0,150), ((470, 470), (423.34, 470), (423.34, 703.33), (330,703.33),(330, 656.67 ),(376.67, 656.67), (376.67, 470), (330, 470), (400, 400)))

    pygame.draw.line(screen, (0, 0, 0), (101.67, 50), (101.67, 750), 2)
    pygame.draw.line(screen, (0, 0, 0), (148.34, 50), (148.34, 750), 2)
    pygame.draw.line(screen, (0, 0, 0), (195, 50), (195, 750), 2)

    pygame.draw.line(screen, (0, 0, 0), (330, 50), (330 , 750), 2)
    pygame.draw.line(screen, (0, 0, 0), (283.33, 50), (283.33, 750), 2)
    pygame.draw.line(screen, (0, 0, 0), (236.66, 50), (236.66, 750), 2)



    pygame.draw.line(screen, (0, 0, 0), (376.67, 50), (376.67, 330), 2)
    pygame.draw.line(screen, (0, 0, 0), (423.34, 50), (423.34, 330), 2)

    pygame.draw.line(screen, (0, 0, 0), (376.67, 470), (376.67, 750), 2)
    pygame.draw.line(screen, (0, 0, 0), (423.34, 470), (423.34, 750), 2)

    pygame.draw.line(screen, (0, 0, 0), (469 , 50), (469, 750), 2)
    pygame.draw.line(screen, (0, 0, 0), (516.68, 50), (516.68, 750), 2)




    pygame.draw.line(screen, (0, 0, 0), (563.35, 50), (563.35, 750), 2)
    pygame.draw.line(screen, (0, 0, 0), (610.02, 50), (610.02, 750), 2)
    pygame.draw.line(screen, (0, 0, 0), (656.67, 50), (656.67, 750), 2)
    pygame.draw.line(screen, (0, 0, 0), (703.34, 50), (703.34, 750), 2)






    pygame.draw.line(screen, (0, 0, 0), (50, 101.67), (750, 101.67), 2)
    pygame.draw.line(screen, (0, 0, 0), (50, 148.34), (750, 148.34), 2)
    pygame.draw.line(screen, (0, 0, 0), (50, 195), (750, 195), 2)
    pygame.draw.line(screen, (0, 0, 0), (50, 241.67), (750, 241.67), 2)
    pygame.draw.line(screen, (0, 0, 0), (50, 288.34), (750, 288.34), 2)


    pygame.draw.line(screen, (0, 0, 0), (50, 330), (750, 330), 2)




    pygame.draw.line(screen, (0, 0, 0), (50, 376.67), (330, 376.67), 2)
    pygame.draw.line(screen, (0, 0, 0), (50, 423.33), (330, 423.33), 2)



    pygame.draw.line(screen, (0, 0, 0), (470, 376.67), (750, 376.67), 2)
    pygame.draw.line(screen, (0, 0, 0), (470, 423.33), (750, 423.33), 2)



    pygame.draw.line(screen, (0, 0, 0), (50, 469), (750, 469), 2)




    pygame.draw.line(screen, (0, 0, 0), (50, 516.67), (750, 516.67), 2)
    pygame.draw.line(screen, (0, 0, 0), (50, 563.34), (750, 563.34), 2)
    pygame.draw.line(screen, (0, 0, 0), (50, 610), (750, 610), 2)
    pygame.draw.line(screen, (0, 0, 0), (50, 656.67), (750, 656.67), 2)
    pygame.draw.line(screen, (0, 0, 0), (50, 703.33), (750, 703.33), 2)






    pygame.draw.rect(screen, ((190, 0, 0)), (55, 55, 275, 275))
    pygame.draw.rect(screen, ((0, 0, 150)), (55, 470, 275, 275))
    pygame.draw.rect(screen, (((0, 190, 0))), (470, 55, 275, 275))
    pygame.draw.rect(screen, ((150, 150, 0)), (470, 470, 275, 275))






    pygame.draw.rect(screen, ((190, 190, 190)), (101.67, 101.67, 186.67, 186.67),border_radius=15)
    pygame.draw.rect(screen, ((190, 190, 190)), (101.67, 516.67, 186.67, 186.67),border_radius=15)
    pygame.draw.rect(screen, ((190, 190, 190)), (516.67, 101.67, 186.67, 186.67),border_radius=15)
    pygame.draw.rect(screen, ((190, 190, 190)), (516.67, 516.67, 186.67, 186.67),border_radius=15)

    pygame.draw.line(screen, (0, 0, 0), (330, 330), (470, 470), 2)
    pygame.draw.line(screen, (0, 0, 0), (330, 470), (470, 330), 2)





    #red
    pygame.draw.circle(screen,(190, 0, 0),(143.33, 143.33),20)
    pygame.draw.circle(screen,(190, 0, 0),(143.33, 236.66),20)

    pygame.draw.circle(screen, (190, 0, 0), (236, 143.33 ), 20)
    pygame.draw.circle(screen, (190, 0, 0), (236.66, 236.66), 20)





    #green

    pygame.draw.circle(screen, (0, 190, 0), (563.33, 143.33), 20)
    pygame.draw.circle(screen, (0, 190, 0), (563.33, 236.66), 20)

    pygame.draw.circle(screen, (0, 190, 0), (236+420, 143.33), 20)
    pygame.draw.circle(screen, (0, 190, 0), (236.66+420, 236.66), 20)

    #blue

    pygame.draw.circle(screen,(0, 0, 150),(143.33,563.33),20)
    pygame.draw.circle(screen, (0, 0, 150), (143.33, 236.66+420), 20)

    pygame.draw.circle(screen, (0, 0, 150), (236, 143.33+420), 20)
    pygame.draw.circle(screen, (0, 0, 150), (236.66, 236.66+420), 20)



    #yellow
    pygame.draw.circle(screen, (150, 150, 0), (143.33+420, 563.33), 20)
    pygame.draw.circle(screen, (150, 150, 0), (143.33+420, 236.66 + 420), 20)

    pygame.draw.circle(screen, (150, 150, 0), (236+420, 143.33 + 420), 20)
    pygame.draw.circle(screen, (150, 150, 0), (236.66+420, 236.66 + 420), 20)

    pygame.draw.polygon(screen, (255,215,0), [(353.333,148.33),(358.5,162.33),(376.666,162.33),(361.5,171.33),(367,186.83),(353.333,176.83),(339.5,186.83),(345,171.33),(330,162.33),(348.2,162.33)])

def draw_menu():
    pass



def draw_tokens():
    pass

