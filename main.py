import math
import pygame
#import numpy as np
pygame.init()
#Class----------------------------------------------------------------------------------------------------------------------
class Bird(pygame.sprite.Sprite):
    chances=[4,4]
    def __init__(self,_type,player):
        super().__init__()
        self._type=_type
        if self.player==1:
            self.image = pygame.transform.scale(pygame.image.load(f'Images/birds/{_type}.png').convert_alpha(),(20,20))
            self.rect = self.image.get_rect()
            if self._type=='red':
                self.rect.center=(315,580)
            elif self._type=='blue':
                self.rect.center=(350,685)
            elif self._type=='chuck':
                self.rect.center=(385,685)
            elif self._type=='bomb':    
                self.rect.center=(420,685)
        else:
            self.image =pygame.transform.flip(pygame.transform.scale(pygame.image.load(f'Images/birds/{_type}.png').convert_alpha(),(20,20)),True,False)
            self.rect = self.image.get_rect()
            if self._type=='red':
                self.rect.center=(870,580)
            elif self._type=='blue':
                self.rect.center=(835,685)
            elif self._type=='chuck':
                self.rect.center=(800,685)
            elif self._type=='bomb':    
                self.rect.center=(765,685)
        self.vel_x=0
        self.vel_y=0
        self.grav=False
        self.player=player
        self.drag=False
        self.launch=False
    def update(self):
        if self.player==1:
            if Bird.chances[0]==4:
            
                if self._type=='red':
                    self.rect.center=(315,580)
                elif self._type=='blue':
                    self.rect.center=(350,685)
                elif self._type=='chuck':
                    self.rect.center=(385,685)
                elif self._type=='bomb':    
                    self.rect.center=(420,685)
            elif Bird.chances[0]==3:
                if self._type=='blue':
                    self.rect.center=(315,580)
                elif self._type=='chuck':
                    self.rect.center=(350,685)
                elif self._type=='bomb':
                    self.rect.center=(385,685)
            elif Bird.chances[0]==2:
                if self._type=='chuck':
                    self.rect.center=(315,580)
                elif self._type=='bomb':
                    self.rect.center=(350,685)
            elif Bird.chances[0]==1:
                if self._type=='bomb':
                    self.rect.center=(315,580)
        if self.player==2:
            if Bird.chances[1]==4:
                if self._type=='red':
                    self.rect.center=(870,580)
                elif self._type=='blue':
                    self.rect.center=(835,685)
                elif self._type=='chuck':
                    self.rect.center=(800,685)
                elif self._type=='bomb':    
                    self.rect.center=(765,685)
            elif Bird.chances[1]==3:
                if self._type=='blue':
                    self.rect.center=(870,580)
                elif self._type=='chuck':
                    self.rect.center=(835,685)
                elif self._type=='bomb':
                    self.rect.center=(800,685)
            elif Bird.chances[1]==2:
                if self._type=='chuck':
                    self.rect.center=(870,580)
                elif self._type=='bomb':
                    self.rect.center=(835,685)
            elif Bird.chances[1]==1:
                if self._type=='bomb':
                    self.rect.center=(870,580)
        self.rect.centerx+=self.vel_x
        self.rect.centery+=self.vel_y
        if self.grav:
            self.vel_y+=self.grav
        screen.blit(self.image,self.rect)
    def shoot(self):
        if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = pygame.mouse.get_pos()
                    self.drag=True
        if event.type == pygame.MOUSEBUTTONUP:
                    self.drag=False
                    self.launch=True
        if self.drag:                
            red_rect.centerx = mouse_pos[0]
            red_rect.centery = mouse_pos[1]
        if self.launch:
            if Bird.chances[0]==Bird.chances[1]:
                if (self.rect.centerx!=315 or self.rect.centery!=580):
                    self.vel_x=(315-self.rect.centerx)/8
                    self.vel_y=(580-self.rect.centery)/8
                    self.grav=True
                    self.launch=False
            else:
                if (self.rect.centerx!=870 or self.rect.centery!=580):
                    self.vel_x=(870-self.rect.centerx)/8
                    self.vel_y=(580-self.rect.centery)/8
                    self.grav=True
                    self.launch=False
#----------------------------------------------------------------------------------
class Block(pygame.sprite.Sprite):
    def __init__(self,_type,posn):
        super().__init__()
        self._type=_type
        self.image = pygame.transform.scale(pygame.image.load(f"Images/tower items/{_type}.png").convert_alpha(),(80,40))
        self.rect = self.image.get_rect()
        if posn[0]==2:
            self.rect.bottomleft=(1000 + (posn[1] * 80), 690 - (posn[2] * 40))
        else:
            self.rect.bottomleft=(140 - (posn[1] * 80), 690 - (posn[2] * 40))
        self.health=400
    def update(self):
        if self.health==400:
            screen.blit(self.image,self.rect)
        elif self.health<400 and self.health>0:
            self.image = pygame.transform.scale(pygame.image.load(f'Images/tower items/{self._type}_d.png').convert_alpha(),(80,40))
            self.rect = self.image.get_rect()
            screen.blit(self.image,self.rect)
        
        



#extra functions------------------------------------------------------------------------------------------------------------
def collision_bird(rect1: Bird,rect2: Block):
    if rect1.colliderect(rect2):
        # Calculate differences
        dx = abs(rect1.centerx - rect2.centerx) - ((rect1.width+rect2.width)/2)
        dy = abs(rect1.centery - rect2.centery) - ((rect1.height+rect2.height)/2)

        # Check which direction collision is stronger
        if dx < 0 and dx<dy:#top collision
            if abs(rect1.vel_y)>12:
                rect1.vel_y=rect1.vel_y/(5)
                rect1.vel_x=rect1.vel_x/(5)
                if rect1._type=='red':
                    rect2.health-=300
                elif rect1._type=='blue':
                    if rect2._type=='ice':
                        rect2.health-=400
                    else:
                        rect2.health-=200
                elif rect1._type=='chuck':
                    if rect2._type=='wood':
                        rect2.health-=400
                    else:
                        rect2.health-=200
                else:
                    if rect2._type=='rock':
                        rect2.health-=400
                    else:
                        rect2.health-=200
            else:
                rect1.vel_y=rect1.vel_y/(-5)
                rect1.vel_x=rect1.vel_x/(5)
        else:
            if abs(rect1.vel_x)>12:
                rect1.vel_y=rect1.vel_y/(5)
                rect1.vel_x=rect1.vel_x/(5)
                if rect1._type=='red':
                    rect2.health-=300
                elif rect1._type=='blue':
                    if rect2._type=='ice':
                        rect2.health-=400
                    else:
                        rect2.health-=200
                elif rect1._type=='chuck':
                    if rect2._type=='wood':
                        rect2.health-=400
                    else:
                        rect2.health-=200
                else:
                    if rect2._type=='rock':
                        rect2.health-=400
                    else:
                        rect2.health-=200
            else:
                rect1.vel_y=rect1.vel_y/(5)
                rect1.vel_x=rect1.vel_x/(-5)
def shoot_():
    if Bird.chances[0]==Bird.chances[1]:
        Bird.chances[0]-=1
    else:
        Bird.chances[1]-=1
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
tower_items_1=[['wood','rock','ice','wood'],['ice','rock','wood','wood']]
tower_items_2=[['wood','rock','ice','wood'],['ice','rock','wood','wood']]
#todelete
launch=False
vel_x=0
vel_y=0
#App variables---------------------------------------------------------------------------------------------------------------

#Surface,rectangles and image initiation-------------------------------------------------------------------------------------
#start page
start_page = pygame.image.load('Images/Background/startpage.png.webp').convert()
start_page = pygame.transform.scale(start_page,(1200,800))
title_image = pygame.image.load('Images/Titles/Angry_Birds_logos.svg.png').convert_alpha()
title_image = pygame.transform.scale(title_image,(1000,200))
red_image = pygame.image.load('Images/birds/red.png').convert_alpha()
red_image = pygame.transform.scale(red_image,(200,200))
family_image = pygame.image.load('Images/birds/family.png').convert_alpha()
family_image = pygame.transform.scale(family_image,(400,300))
play_button = pygame.image.load('Images/Buttons/Play.png').convert_alpha()
play_button = pygame.transform.scale(play_button,(300,150))
play_rect = play_button.get_rect(center = (600,600))
exit_button = pygame.image.load('Images/Buttons/exit.png').convert_alpha()
exit_button = pygame.transform.scale(exit_button,(120,120))
exit_rect = exit_button.get_rect(center = (1120,720))

#game page
game_page = pygame.image.load('Images/Background/game_display.jpg').convert()
game_page = pygame.transform.scale(game_page,(1200,800))
sling_image = pygame.image.load('Images/Slingshots/slingshot.png').convert_alpha()
sling_image = pygame.transform.scale(sling_image,(30,120))
slingr_image = pygame.transform.flip(sling_image,True,False)
red_image_game = pygame.transform.scale(red_image,(20,20))
red_rect=red_image_game.get_rect(center =(315,580))
blue_image_game=pygame.image.load('Images/birds/blue.png').convert_alpha()
blue_image_game=pygame.transform.scale(blue_image_game,(20,20))
blue_rect=blue_image_game.get_rect(center =(280,685))
wood = pygame.image.load('Images/tower items/wood.png').convert_alpha()
wood = pygame.transform.scale(wood,(80,40))
ice = pygame.image.load('Images/tower items/ice.png').convert_alpha()
ice = pygame.transform.scale(ice,(80,40))
rock = pygame.image.load('Images/tower items/rock.png').convert_alpha()
rock = pygame.transform.scale(rock,(80,40))
wood_d = pygame.image.load('Images/tower items/wood_d.png').convert_alpha()
wood_d = pygame.transform.scale(wood_d,(80,40))
ice_d = pygame.image.load('Images/tower items/ice_d.png').convert_alpha()
ice_d = pygame.transform.scale(ice_d,(80,40))
rock_d = pygame.image.load('Images/tower items/rock_d.png').convert_alpha()
rock_d = pygame.transform.scale(rock_d,(80,40))
#--------
for i_, row in enumerate(tower_items_1):
    for j_, cell in enumerate(row):
        tower_items_1[i_][j_]=Block(cell,[1,i_,j_])
for i_, row in enumerate(tower_items_2):
    for j_, cell in enumerate(row):
        tower_items_2[i_][j_]=Block(cell,[2,i_,j_])

#--------
#match select page
match_select_page = pygame.image.load('Images/Background/match_select_page.jpg').convert()
match_select_page = pygame.transform.scale(match_select_page,(1200,800))
one_button = pygame.image.load('Images/Buttons/1.png').convert_alpha()
one_rect = one_button.get_rect(center = (300,400))
two_button = pygame.image.load('Images/Buttons/2.png').convert_alpha()
two_rect = one_button.get_rect(center = (600,400))
three_button = pygame.image.load('Images/Buttons/3.png').convert_alpha()
three_rect = one_button.get_rect(center = (900,400))
back_button = pygame.image.load('Images/Buttons/back.png').convert_alpha()
back_button = pygame.transform.scale(back_button,(100,100))
back_rect = back_button.get_rect(topleft = (10,10))


#GAME LOOP----------------------------------------------------------------------------------------------------------------------------
while power:
    mouse_pos=pygame.mouse.get_pos()
    
    if displaymenu_==0:
        screen.blit(start_page,(0,0))
        screen.blit(red_image,(150+(25*(math.sin(time/25))),400-(20*(math.cos(time/25)))))
        screen.blit(family_image,(770+(25*(math.cos(time/25))),320-(20*(math.sin(time/25)))))
        screen.blit(title_image,(120,50+(25*(math.sin(time/25)))))
        screen.blit(play_button,play_rect)
        screen.blit(exit_button,exit_rect)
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
        screen.blit(match_select_page,(0,0))
        screen.blit(one_button,one_rect)
        screen.blit(two_button,two_rect)
        screen.blit(three_button,three_rect)
        screen.blit(back_button,back_rect)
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
        screen.blit(game_page,(0,0))
        screen.blit(back_button,back_rect)
        screen.blit(sling_image,(300,570))
        screen.blit(slingr_image,(870,570))
        #screen display of tower items
        for i_, row in enumerate(tower_items_1):
            for j_, cell in enumerate(row):
                tower_items_1[i_][j_].update()
        for i_, row in enumerate(tower_items_2):
            for j_, cell in enumerate(row):
                tower_items_2[i_][j_].update()
        #collision mechanism
#for i in tower_items_1:
 #           for j in i:
  #              if j[2].colliderect(red_rect) and j[1]>0:
   #                 if (vel_x**2 + vel_y**2)>150:
    #                    j[1]-=400
     #                   vel_x=vel_x/(5)
      #                  vel_y=vel_y/5
       #             elif (vel_x**2+vel_y**2)>70:
        #                j[1]-=200
         #               vel_x=vel_x/(-5)
          #              vel_y=vel_y/5
           #         else:
            #            vel_x= vel_x/(-5)
             #           vel_y=(vel_y)/(-5)
        if back_rect.collidepoint(mouse_pos):
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    displaymenu_=1
                    for i_, row in enumerate(tower_items_1):
                        for j_, cell in enumerate(row):
                            cell[1]=400
                            red_rect.x = 305
                            red_rect.y = 580
                            vel_x=0
                            vel_y=0
                            grav_on=False
        screen.blit(red_image_game,red_rect)
        screen.blit(blue_image_game,blue_rect)
        #shoot mechanism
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
            if (red_rect.x!=305 or red_rect.y!=580):
                vel_x=(305-red_rect.x)/8
                vel_y=(580-red_rect.y)/8
                grav_on=True
                launch=False
        red_rect.x += vel_x
        red_rect.y += vel_y
        if grav_on:vel_y+=gravity
        if red_rect.bottom > 690 and vel_y>0: 
            vel_y = (-0.4)*vel_y
            vel_x = (0.4)*vel_x
        if  (vel_x**2 + vel_y**2)<=0.01 and red_rect.bottom > 685:
            grav_on=False
            vel_y=0
            vel_x=0
            red_rect.bottom=690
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