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
        self.typeno=0
        self.player=player
        if self.player==1:
            self.image = pygame.transform.scale(pygame.image.load(f'Images/birds/{_type}.png').convert_alpha(),(25,25))
            self.rect = self.image.get_rect()
            if self._type=='red':
                self.rect.center=(315,580)
                self.typeno=4
            elif self._type=='blue':
                self.rect.center=(350,685)
                self.typeno=3
            elif self._type=='chuck':
                self.rect.center=(385,685)
                self.typeno=2
            elif self._type=='bomb':    
                self.rect.center=(420,685)
                self.typeno=1
        else:
            self.image =pygame.transform.flip(pygame.transform.scale(pygame.image.load(f'Images/birds/{_type}.png').convert_alpha(),(25,25)),True,False)
            self.rect = self.image.get_rect()
            if self._type=='red':
                self.rect.center=(890,580)
                self.typeno=4
            elif self._type=='blue':
                self.rect.center=(855,685)
                self.typeno=3
            elif self._type=='chuck':
                self.rect.center=(820,685)
                self.typeno=2
            elif self._type=='bomb':    
                self.rect.center=(785,685)
                self.typeno=1
        self.vel_x=0
        self.vel_y=0
        self.grav=False
        self.drag=False
        self.launch=False
    def update(self):
        if not self.drag:
            if self.player==1:
                if Bird.chances[0]==4:
                    if self._type=='red':
                        self.rect.center=(315,580)
                    elif self._type=='blue':
                        self.rect.center=(350,680)
                    elif self._type=='chuck':
                        self.rect.center=(385,680)
                    elif self._type=='bomb':    
                        self.rect.center=(420,680)
                elif Bird.chances[0]==3:
                    if self._type=='blue':
                        self.rect.center=(315,580)
                    elif self._type=='chuck':
                        self.rect.center=(350,680)
                    elif self._type=='bomb':
                        self.rect.center=(385,680)
                elif Bird.chances[0]==2:
                    if self._type=='chuck':
                        self.rect.center=(315,580)
                    elif self._type=='bomb':
                        self.rect.center=(350,680)
                elif Bird.chances[0]==1:
                    if self._type=='bomb':
                        self.rect.center=(315,580)
            if self.player==2:
                if Bird.chances[1]==4:
                    if self._type=='red':
                        self.rect.center=(885,580)
                    elif self._type=='blue':
                        self.rect.center=(850,680)
                    elif self._type=='chuck':
                        self.rect.center=(815,680)
                    elif self._type=='bomb':    
                        self.rect.center=(780,680)
                elif Bird.chances[1]==3:
                    if self._type=='blue':
                        self.rect.center=(885,580)
                    elif self._type=='chuck':
                        self.rect.center=(850,680)
                    elif self._type=='bomb':
                        self.rect.center=(815,680)
                elif Bird.chances[1]==2:
                    if self._type=='chuck':
                        self.rect.center=(885,580)
                    elif self._type=='bomb':
                        self.rect.center=(850,680)
                elif Bird.chances[1]==1:
                    if self._type=='bomb':
                        self.rect.center=(885,580)
        self.rect.centerx+=self.vel_x
        self.rect.centery+=self.vel_y
        if self.grav:
            self.vel_y+=self.grav
        screen.blit(self.image,self.rect)
    def shoot(self,mouse_pos,event):
        if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = pygame.mouse.get_pos()
                    self.drag=True
        if event.type == pygame.MOUSEBUTTONUP:
                    self.drag=False
                    self.launch=True
        if self.drag:                
            self.rect.centerx = mouse_pos[0]
            self.rect.centery = mouse_pos[1]
        if self.launch:
            if Bird.chances[0]==Bird.chances[1]:
                if (self.rect.centerx!=315 or self.rect.centery!=580):
                    self.vel_x=(315-self.rect.centerx)/4
                    self.vel_y=(580-self.rect.centery)/4
                    self.grav=True
                    self.launch=False
                    Bird.chances[0]-=1
            else:
                if (self.rect.centerx!=870 or self.rect.centery!=580):
                    self.vel_x=(870-self.rect.centerx)/4
                    self.vel_y=(580-self.rect.centery)/4
                    self.grav=True
                    self.launch=False
                    Bird.chances[1]-=1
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
            screen.blit(self.image,self.rect)
        
        



#extra functions------------------------------------------------------------------------------------------------------------
def collision_bird(bird:Bird,block:Block):
    if bird.rect.colliderect(block.rect):
        # Calculate differences
        dx = abs(bird.rect.centerx - block.rect.centerx) - ((bird.rect.width+block.rect.width)/2)
        dy = abs(bird.rect.centery - block.rect.centery) - ((bird.rect.height+block.rect.height)/2)

        # Check which direction collision is stronger
        if dx < 0 and dx<dy:#top collision
            if abs(bird.vel_y)>12:
                bird.vel_y=bird.vel_y/(5)
                bird.vel_x=bird.vel_x/(5)
                if bird._type=='red':
                    block.health-=300
                elif bird._type=='blue':
                    if block._type=='ice':
                        block.health-=400
                    else:
                        block.health-=200
                elif bird._type=='chuck':
                    if block._type=='wood':
                        block.health-=400
                    else:
                        block.health-=200
                else:
                    if block._type=='rock':
                        block.health-=400
                    else:
                        block.health-=200
            else:
                bird.vel_y=bird.vel_y/(-5)
                bird.vel_x=bird.vel_x/(5)
        else:
            if abs(bird.vel_x)>12:
                bird.vel_y=bird.vel_y/(5)
                bird.vel_x=bird.vel_x/(5)
                if bird._type=='red':
                    block.health-=300
                elif bird._type=='blue':
                    if block._type=='ice':
                        block.health-=400
                    else:
                        block.health-=200
                elif bird._type=='chuck':
                    if block._type=='wood':
                        block.health-=400
                    else:
                        block.health-=200
                else:
                    if block._type=='rock':
                        block.health-=400
                    else:
                        block.health-=200
            else:
                bird.vel_y=bird.vel_y/(5)
                bird.vel_x=bird.vel_x/(-5)
power=True
screen = pygame.display.set_mode((1200,800))
pygame.display.set_caption('Angry Birds Local Multiplayer')
clock = pygame.time.Clock()
#General Variables-----------------------------------------------------------------------------------------------------------
displaymenu_=2                          #to decide the screen display
time=0                                  #to track relative time per loop
match_no=0
tower_items_1=[['wood','rock','ice','wood'],['ice','rock','wood','wood']]
tower_items_2=[['wood','rock','ice','wood'],['ice','rock','wood','wood']]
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
text_display1=pygame.font.Font("Fonts/White Beach.otf", 50).render("Player 1 Turn!",True,(255,0,0))
text_display2=pygame.font.Font("Fonts/White Beach.otf", 50).render("Player 2 Turn!",True,(0,0,255))
#--------
for i_, row in enumerate(tower_items_1):
    for j_, cell in enumerate(row):
        tower_items_1[i_][j_]=Block(cell,[1,i_,j_])
for i_, row in enumerate(tower_items_2):
    for j_, cell in enumerate(row):
        tower_items_2[i_][j_]=Block(cell,[2,i_,j_])
###
red1=Bird('red',1)
blue1=Bird('blue',1)
chuck1=Bird('chuck',1)
bomb1=Bird('bomb',1)
red2=Bird('red',2)
blue2=Bird('blue',2)
chuck2=Bird('chuck',2)
bomb2=Bird('bomb',2)
birds_group=pygame.sprite.Group()
birds_group.add(red1)
birds_group.add(blue1)
birds_group.add(chuck1)
birds_group.add(bomb1)
birds_group.add(red2)
birds_group.add(blue2)
birds_group.add(chuck2)
birds_group.add(bomb2)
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
    same_chance=(Bird.chances[0]==Bird.chances[1])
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
        if same_chance:
            screen.blit(text_display1,(470,100))
        else:
            screen.blit(text_display2,(470,100))
        #screen display of tower items
        for i_, row in enumerate(tower_items_1):
            for j_, cell in enumerate(row):
                tower_items_1[i_][j_].update()
        for i_, row in enumerate(tower_items_2):
            for j_, cell in enumerate(row):
                tower_items_2[i_][j_].update()
        #collision
        for i in birds_group:
            if same_chance:
                for i_, row in enumerate(tower_items_1):
                    for j_, cell in enumerate(row):
                        collision_bird(i,cell)
            else:
                for i_, row in enumerate(tower_items_2):
                    for j_, cell in enumerate(row):
                        collision_bird(i,cell)

        #view of birds
        for i in birds_group:
            i.update()
        #shoot mechanism
        for i in birds_group:
            if i.rect.collidepoint(mouse_pos):
                if Bird.chances[i.player-1]==i.typeno:
                    i.shoot(mouse_pos,event)
            if i.rect.bottom > 690 and i.vel_y>0: 
                i.vel_y = (-0.4)*i.vel_y
                i.vel_x = (0.4)*i.vel_x
            if   abs(i.vel_y)<=0.1 and i.rect.bottom > 685:
                i.grav=False
                i.vel_y=0
                i.vel_x=0
                i.rect.bottom=690
        if back_rect.collidepoint(mouse_pos):
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    displaymenu_=1
                    for i_, row in enumerate(tower_items_1):
                        for j_, cell in enumerate(row):
                            cell.health=400
                    for i in birds_group:
                        i.grav=False
                    Bird.chances=[4,4]
        if Bird.chances==[0,0]:
            Bird.chances=[4,4]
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