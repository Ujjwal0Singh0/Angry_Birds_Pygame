import math
import pygame
#import numpy as np
pygame.init()
power=True
screen = pygame.display.set_mode((1200,800))
pygame.display.set_caption('Angry Birds Local Multiplayer')
clock = pygame.time.Clock()
#General Variables-----------------------------------------------------------------------------------------------------------
displaymenu_=2                          #to decide the screen display
time=0                                  #to track relative time per loop
mouse_pos=pygame.mouse.get_pos()
match_no=0
gravity=0.25
grav_on=False
drag=False
vel_x=0
vel_y=0
launch=False
tower_items_1=[[['w',400],['r',400],['i',400],['w',400]],[['i',400],['r',400],['w',400],['w',400]]]
#Surface,rectangles and image initiation-------------------------------------------------------------------------------------
#start page
start_page = pygame.image.load('Images/Background/startpage.png.webp').convert()
start_page_resized = pygame.transform.scale(start_page,(1200,800))
title_image = pygame.image.load('Images/Titles/Angry_Birds_logos.svg.png').convert_alpha()
title_image_resized = pygame.transform.scale(title_image,(1000,200))
red_image = pygame.image.load('Images/birds/red.png').convert_alpha()
red_resized_image = pygame.transform.scale(red_image,(200,200))
family_image = pygame.image.load('Images/birds/family.png').convert_alpha()
family_resized_image = pygame.transform.scale(family_image,(400,300))
play_button = pygame.image.load('Images/Buttons/Play.png').convert_alpha()
play_button_resized = pygame.transform.scale(play_button,(300,150))
play_rect = play_button_resized.get_rect(center = (600,600))
exit_button = pygame.image.load('Images/Buttons/exit.png').convert_alpha()
exit_button_resized = pygame.transform.scale(exit_button,(120,120))
exit_rect = exit_button_resized.get_rect(center = (1120,720))

#game page
game_page = pygame.image.load('Images/Background/game_display.jpg').convert()
game_page_resized = pygame.transform.scale(game_page,(1200,800))
sling_image = pygame.image.load('Images/Slingshots/slingshot.png').convert_alpha()
sling_image_resized = pygame.transform.scale(sling_image,(30,120))
slingr_image = pygame.image.load('Images/Slingshots/slingshot_reverse.png').convert_alpha()
slingr_image_resized = pygame.transform.scale(slingr_image,(30,120))
red_image_resized_game = pygame.transform.scale(red_image,(20,20))
red_rect=red_image_resized_game.get_rect(center =(315,580))
wood = pygame.image.load('Images/tower items/wood.png').convert_alpha()
wood_resize = pygame.transform.scale(wood,(80,40))
ice = pygame.image.load('Images/tower items/ice.png').convert_alpha()
ice_resize = pygame.transform.scale(ice,(80,40))
rock = pygame.image.load('Images/tower items/rock.png').convert_alpha()
rock_resize = pygame.transform.scale(rock,(80,40))
wood_d = pygame.image.load('Images/tower items/wood_d.png').convert_alpha()
wood_d_resize = pygame.transform.scale(wood_d,(80,40))
ice_d = pygame.image.load('Images/tower items/ice_d.png').convert_alpha()
ice_d_resize = pygame.transform.scale(ice_d,(80,40))
rock_d = pygame.image.load('Images/tower items/rock_d.png').convert_alpha()
rock_d_resize = pygame.transform.scale(rock_d,(80,40))
#--------
#--------
#match select page
match_select_page = pygame.image.load('Images/Background/match_select_page.jpg').convert()
match_select_page_resized = pygame.transform.scale(match_select_page,(1200,800))
one_button = pygame.image.load('Images/Buttons/1.png').convert_alpha()
one_rect = one_button.get_rect(center = (300,400))
two_button = pygame.image.load('Images/Buttons/2.png').convert_alpha()
two_rect = one_button.get_rect(center = (600,400))
three_button = pygame.image.load('Images/Buttons/3.png').convert_alpha()
three_rect = one_button.get_rect(center = (900,400))
back_button = pygame.image.load('Images/Buttons/back.png').convert_alpha()
back_button_resized = pygame.transform.scale(back_button,(100,100))
back_rect = back_button_resized.get_rect(topleft = (10,10))


#GAME LOOP----------------------------------------------------------------------------------------------------------------------------
while power:
    mouse_pos=pygame.mouse.get_pos()
    
    if displaymenu_==0:
        screen.blit(start_page_resized,(0,0))
        screen.blit(red_resized_image,(150+(25*(math.sin(time/25))),400-(20*(math.cos(time/25)))))
        screen.blit(family_resized_image,(770+(25*(math.cos(time/25))),320-(20*(math.sin(time/25)))))
        screen.blit(title_image_resized,(120,50+(25*(math.sin(time/25)))))
        screen.blit(play_button_resized,play_rect)
        screen.blit(exit_button_resized,exit_rect)
        if play_rect.collidepoint(mouse_pos):
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    displaymenu_=1
        if exit_rect.collidepoint(mouse_pos):
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    power=False
#-----------------------------------------------------------------------------------------
    if displaymenu_==1:
        screen.blit(match_select_page_resized,(0,0))
        screen.blit(one_button,one_rect)
        screen.blit(two_button,two_rect)
        screen.blit(three_button,three_rect)
        screen.blit(back_button_resized,back_rect)
        if back_rect.collidepoint(mouse_pos):
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    displaymenu_=0
        if one_rect.collidepoint(mouse_pos):
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    displaymenu_=2
                    match_no=0
        if two_rect.collidepoint(mouse_pos):
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    displaymenu_=2
                    match_no=1
        if three_rect.collidepoint(mouse_pos):
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    displaymenu_=2
                    match_no=2
#-------------------------------------------------------------------------------------------
    if displaymenu_==2:
        screen.blit(game_page_resized,(0,0))
        screen.blit(back_button_resized,back_rect)
        screen.blit(sling_image_resized,(300,570))
        screen.blit(slingr_image_resized,(870,570))
        #screen display of tower items
        for i_, row in enumerate(tower_items_1):
            for j_, cell in enumerate(row):
                # cell is something like ['w', 400]
                if cell[0] == 'w':
                    cell.append(wood_resize.get_rect(bottomleft=(1000 + (i_ * 80), 690 - (j_ * 40))))
                    if cell[1] > 200:
                        screen.blit(wood_resize, cell[2])
                    elif cell[1] > 0:
                        cell[2] = wood_d_resize.get_rect(bottomleft=(1000 + (i_ * 80), 690 - (j_ * 40)))
                        screen.blit(wood_d_resize, cell[2])
                if cell[0] == 'i':
                    cell.append(ice_resize.get_rect(bottomleft=(1000 + (i_ * 80), 690 - (j_ * 40))))
                    if cell[1] > 200:
                        screen.blit(ice_resize, cell[2])
                    elif cell[1] > 0:
                        cell[2] = ice_d_resize.get_rect(bottomleft=(1000 + (i_ * 80), 690 - (j_ * 40)))
                        screen.blit(ice_d_resize, cell[2])
                if cell[0] == 'r':
                    cell.append(rock_resize.get_rect(bottomleft=(1000 + (i_ * 80), 690 - (j_ * 40))))
                    if cell[1] > 200:
                        screen.blit(rock_resize, cell[2])
                    elif cell[1] > 0:
                        cell[2] = rock_d_resize.get_rect(bottomleft=(1000 + (i_ * 80), 690 - (j_ * 40)))
                        screen.blit(rock_d_resize, cell[2])
        #collision mechanism
        for i in tower_items_1:
            for j in i:
                if j[2].colliderect(red_rect) and j[1]>0:
                    if (vel_x**2 + vel_y**2)>150:
                        j[1]-=400
                        vel_x=vel_x/(5)
                        vel_y=vel_y/5
                    elif (vel_x**2+vel_y**2)>70:
                        j[1]-=200
                        vel_x=vel_x/(-5)
                        vel_y=vel_y/5
                    else:
                        vel_x= vel_x/(-5)
                        vel_y=(vel_y)/(-5)
                
        if back_rect.collidepoint(mouse_pos):
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    displaymenu_=1
        screen.blit(red_image_resized_game,red_rect)
        if red_rect.collidepoint(mouse_pos):
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = pygame.mouse.get_pos()
                    drag=True
                if event.type == pygame.MOUSEBUTTONUP:
                    drag=False
                    launch=True
        if drag:                
            red_rect.x = mouse_pos[0] - 10
            red_rect.y = mouse_pos[1] - 10
        if launch:
            if (red_rect.x!=315 or red_rect.y!=580):
                vel_x=(315-red_rect.x)/8
                vel_y=(580-red_rect.y)/8
                grav_on=True
                launch=False
        red_rect.x += vel_x
        red_rect.y += vel_y
        if grav_on:vel_y+=gravity
        if red_rect.bottom > 690 and vel_y>0: 
            vel_y = (-0.4)*vel_y
            vel_x = (0.4)*vel_x
#quit mechanism-----------------------------------------------------------------------------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            power = False
#displayupdate------------------------------------------------------------------------------
    pygame.display.update()

    clock.tick(60)
    time+=1
#To quit the game---------------------------------------------------------------------------
pygame.quit()
exit()