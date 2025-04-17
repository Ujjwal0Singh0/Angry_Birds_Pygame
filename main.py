import math
import pygame
pygame.init()
power=True
screen = pygame.display.set_mode((1200,800))
pygame.display.set_caption('Angry Birds Local Multiplayer')
clock = pygame.time.Clock()
#General Variables--------------------------------------------------
displaymenu_=0                          #to decide the screen display
time=0                                  #to track relative time per loop
#Surface,rectangles and image initiation---------------------------------------
#start page
start_page = pygame.image.load('Images/Background/startpage.png.webp').convert()
start_page_resized = pygame.transform.scale(start_page,(1200,800))
title_image = pygame.image.load('Images/Titles/Angry_Birds_logos.svg.png').convert()
title_image_resized = pygame.transform.scale(title_image,(1000,200))
red_image = pygame.image.load('Images/birds/red.png').convert()
red_resized_image = pygame.transform.scale(red_image,(200,200))
play_button = pygame.image.load('Images/Buttons/Play.png').convert_alpha()
play_button_resized = pygame.transform.scale(play_button,(300,150))
play_rect = play_button_resized.get_rect(center = (600,600))
#game page
game_page = pygame.image.load('Images/Background/game_display.jpg').convert()
game_page_resized = pygame.transform.scale(game_page,(1200,800))
#match select page
match_select_page = pygame.image.load('Images/Background/match_select_page.jpg').convert()
match_select_page_resized = pygame.transform.scale(match_select_page,(1200,800))
while power:
    if displaymenu_==0:
        screen.blit(start_page_resized,(0,0))
        screen.blit(red_resized_image,(170+(25*(math.sin(time/25))),400-(20*(math.cos(time/25)))))
        screen.blit(title_image_resized,(120,50+(25*(math.sin(time/25)))))
        screen.blit(play_button_resized,play_rect)

    if displaymenu_==1:
        screen.blit(match_select_page_resized,(0,0))
    if displaymenu_==2:
        screen.blit(game_page_resized,(0,0))
    #quit mechanism---------------------------------------------------    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            power = False
    #displayupdate-----------------------------------------------------
    pygame.display.update()
    clock.tick(60)
    time+=1


#To quit the game------------------------------------------------------
pygame.quit()
exit()