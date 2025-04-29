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
            self.image = BIRD_IMAGES[_type]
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
            self.image =pygame.transform.flip(BIRD_IMAGES[_type],True,False)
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
            self.vel_y+=gravity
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
            if self.player==1:
                if (self.rect.centerx!=315 or self.rect.centery!=580):
                    self.vel_x=(315-self.rect.centerx)/6
                    self.vel_x=min(15,self.vel_x)
                    self.vel_y=(580-self.rect.centery)/6
                    self.vel_y=min(15,self.vel_y)
                    self.grav=True
                    self.launch=False
                    Bird.chances[0]-=1
            else:
                if (self.rect.centerx!=870 or self.rect.centery!=580):
                    self.vel_x=(870-self.rect.centerx)/6
                    self.vel_x=max(-15,self.vel_x)
                    self.vel_y=(580-self.rect.centery)/6
                    self.vel_y=min(15,self.vel_y)
                    self.grav=True
                    self.launch=False
                    Bird.chances[1]-=1
#----------------------------------------------------------------------------------
class Block(pygame.sprite.Sprite):
    def __init__(self,_type,posn):
        super().__init__()
        self._type=_type
        self.image = BLOCK_IMAGES[_type]
        self.rect = self.image.get_rect()
        if posn[0]==2:
            self.rect.bottomleft=(950+ (posn[1] * 80), 690 - (posn[2] * 40))
        else:
            self.rect.bottomleft=(180 - (posn[1] * 80), 690 - (posn[2] * 40))
        self.health=400
        self.damaged=True
    def update(self):
        if self.health==400:
            screen.blit(self.image,self.rect)
        elif self.health<400 and self.health>0:
            if self.damaged:
                self._type+='_d'
                self.damaged=False
            self.image = BLOCK_IMAGES[self._type]
            screen.blit(self.image,self.rect)
#extra functions------------------------------------------------------------------------------------------------------------
def collision_bird(bird: Bird, block: Block):
    if bird.rect.colliderect(block.rect):
        # Calculate differences
        dx = (bird.rect.centerx - block.rect.centerx)
        dy = (bird.rect.centery - block.rect.centery)
        combined_half_width = (bird.rect.width + block.rect.width) / 2
        combined_half_height = (bird.rect.height + block.rect.height) / 2

        overlap_x = combined_half_width - abs(dx)
        overlap_y = combined_half_height - abs(dy)

        if overlap_x < overlap_y:
            # Side collision
            if abs(bird.vel_x) > 12:
                apply_damage(bird, block)
            if block.health>0:
                bird.vel_x *= -0.4
                bird.vel_y *= 0.4
                if dx > 0:
                    bird.rect.left = block.rect.right
                else:
                    bird.rect.right = block.rect.left
            else:
                bird.vel_x *= 0.4
                bird.vel_y *= 0.4
        else:
            # Top/bottom collision
            if abs(bird.vel_y) > 12:
                apply_damage(bird, block)
            if block.health>0:
                bird.vel_y *= -0.4
                bird.vel_x *= 0.4 
                if dy > 0:
                    bird.rect.top = block.rect.bottom
                else:
                    bird.rect.bottom = block.rect.top
            else:
                bird.vel_y *= 0.4
                bird.vel_x *= 0.4
def apply_damage(bird: Bird, block: Block):
    if bird._type == 'red':
        block.health -= 300
    elif bird._type == 'blue':
        if block._type == 'ice':
            block.health -= 400
        else:
            block.health -= 200
    elif bird._type == 'chuck':
        if block._type == 'wood':
            block.health -= 400
        else:
            block.health -= 200
    else:
        if block._type == 'rock':
            block.health -= 400
        else:
            block.health -= 200
power=True
screen = pygame.display.set_mode((1200,800))
pygame.display.set_caption('Angry Birds Local Multiplayer')
clock = pygame.time.Clock()
#General Variables-----------------------------------------------------------------------------------------------------------
displaymenu_=0                            #to decide the screen display
time=0                                  #to track relative time per loop
levelno=0
gravity=0.25
tower1_items_1=[['wood','rock','ice','wood'],['ice','rock','wood','wood']]
tower2_items_1=[['wood','rock','ice','wood'],['ice','rock','wood','wood']]
tower1_items_2=[['wood','rock','ice'],['rock','wood'],['ice']]
tower2_items_2=[['wood','rock','ice'],['rock','wood'],['ice']]
tower1_items_3=[['ice','wood','rock'],['wood'],['ice','wood','rock']]
tower2_items_3=[['ice','wood','rock'],['wood'],['ice','wood','rock']]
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
pygame.font.init()
info_font = pygame.font.SysFont("Arial", 20) 
info_text = info_font.render(
    "Please play slowly. Game is set to low FPS to make it device friendly.",
    True,
    (0, 0, 0)
)

#-----------------------------------------------------------------------------------------------------------------
game_over_font = pygame.font.SysFont('comicsansms', 80)  # or any other font you like
game_over1_text = game_over_font.render('GAME OVER! Player 2 Won!!!', True, (255, 0, 0)) 
game_over2_text = game_over_font.render('GAME OVER! Player 1 Won!!!', True, (0, 0, 255))
game_over1_surface = pygame.Surface((screen.get_width(), screen.get_height()))
game_over1_surface.set_alpha(180)  # transparency: 0=fully transparent, 255=solid
game_over1_surface.fill((255,255, 255))  # black background
game_over2_surface = pygame.Surface((screen.get_width(), screen.get_height()))
game_over2_surface.set_alpha(180)  # transparency: 0=fully transparent, 255=solid
game_over2_surface.fill((255, 255, 255))
text_rect1 = game_over1_text.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2))
text_rect2 = game_over2_text.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2))
game_over1_surface.blit(game_over1_text, text_rect1)
game_over2_surface.blit(game_over2_text,text_rect2)
#Data Structures for game elements---------------------------------------------------------------------------------------------------
BIRD_IMAGES={
    'red': pygame.transform.scale(pygame.image.load('Images/birds/red.png').convert_alpha(), (25,25)),
    'blue': pygame.transform.scale(pygame.image.load('Images/birds/blue.png').convert_alpha(), (25,25)),
    'chuck': pygame.transform.scale(pygame.image.load('Images/birds/chuck.png').convert_alpha(), (25,25)),
    'bomb': pygame.transform.scale(pygame.image.load('Images/birds/bomb.png').convert_alpha(), (25,25)),
}
BLOCK_IMAGES={
    'wood': pygame.transform.scale(pygame.image.load('Images/tower items/wood.png').convert_alpha(),(80,40)),
    'ice': pygame.transform.scale(pygame.image.load('Images/tower items/ice.png').convert_alpha(),(80,40)),
    'rock': pygame.transform.scale(pygame.image.load('Images/tower items/rock.png').convert_alpha(),(80,40)),
    'wood_d':pygame.transform.scale(pygame.image.load('Images/tower items/wood_d.png').convert_alpha(),(80,40)),
    'ice_d':pygame.transform.scale(pygame.image.load('Images/tower items/ice_d.png').convert_alpha(),(80,40)),
    'rock_d':pygame.transform.scale(pygame.image.load('Images/tower items/rock_d.png').convert_alpha(),(80,40)),
}
#--------Declaration of blocks
for i_, row in enumerate(tower1_items_1):
    for j_, cell in enumerate(row):
        tower1_items_1[i_][j_]=Block(cell,[1,i_,j_])
for i_, row in enumerate(tower2_items_1):
    for j_, cell in enumerate(row):
        tower2_items_1[i_][j_]=Block(cell,[2,i_,j_])
for i_, row in enumerate(tower1_items_2):
    for j_, cell in enumerate(row):
        tower1_items_2[i_][j_]=Block(cell,[1,i_,j_])
for i_, row in enumerate(tower2_items_2):
    for j_, cell in enumerate(row):
        tower2_items_2[i_][j_]=Block(cell,[2,i_,j_])
for i_, row in enumerate(tower1_items_3):
    for j_, cell in enumerate(row):
        tower1_items_3[i_][j_]=Block(cell,[1,i_,j_])
for i_, row in enumerate(tower2_items_3):
    for j_, cell in enumerate(row):
        tower2_items_3[i_][j_]=Block(cell,[2,i_,j_])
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

#------------------------------------------------------------------------------------------------------------------------------------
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
                    levelno=1
        if two_rect.collidepoint(mouse_pos):
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    displaymenu_=2
                    levelno=2
        if three_rect.collidepoint(mouse_pos):
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    displaymenu_=2
                    levelno=3
#-------------------------------------------------------------------------------------------
    if displaymenu_==2:
        screen.blit(game_page,(0,0))
        screen.blit(back_button,back_rect)
        screen.blit(sling_image,(300,570))
        screen.blit(slingr_image,(870,570))
        screen.blit(info_text, (530, 20))  # adjust position as needed

        if same_chance:
            screen.blit(text_display1,(470,720))
        else:
            screen.blit(text_display2,(470,720))
        #screen display of tower items
        if levelno==1:
            for i_, row in enumerate(tower1_items_1):
                for j_, cell in enumerate(row):
                    tower1_items_1[i_][j_].update()
            for i_, row in enumerate(tower2_items_1):
                for j_, cell in enumerate(row):
                    tower2_items_1[i_][j_].update()
        elif levelno==2:
            for i_, row in enumerate(tower1_items_2):
                for j_, cell in enumerate(row):
                    tower1_items_2[i_][j_].update()
            for i_, row in enumerate(tower2_items_2):
                for j_, cell in enumerate(row):
                    tower2_items_2[i_][j_].update()
        elif levelno==3:
            for i_, row in enumerate(tower1_items_3):
                for j_, cell in enumerate(row):
                    tower1_items_3[i_][j_].update()
            for i_, row in enumerate(tower2_items_3):
                for j_, cell in enumerate(row):
                    tower2_items_3[i_][j_].update()
        #collision
        if levelno==1:
            tower_items = tower1_items_1 if same_chance else tower2_items_1
        elif levelno==2:
            tower_items = tower1_items_2 if same_chance else tower2_items_2
        elif levelno==3:
            tower_items = tower1_items_3 if same_chance else tower2_items_3
        for i in birds_group:
            for row in tower_items:
                for cell in row:
                    if cell.health>0 and Bird.chances[i.player-1]==i.typeno-1:
                        collision_bird(i, cell)


        #view of birds
        for i in birds_group:
            i.update()
        #shoot mechanism
        for i in birds_group:
            if i.rect.collidepoint(mouse_pos):
                if Bird.chances[i.player-1]==i.typeno:
                    for event in pygame.event.get():
                        i.shoot(mouse_pos,event)
            if i.rect.bottom > 690 and i.vel_y>0: 
                i.vel_y = (-0.4)*i.vel_y
                i.vel_x = (0.4)*i.vel_x
            if   abs(i.vel_y)<=0.1 and i.rect.bottom > 688:
                i.grav=False
                i.vel_y=0
                i.vel_x=0
                i.rect.bottom=690
        if back_rect.collidepoint(mouse_pos):
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    displaymenu_=1
                    for i_, row in enumerate(tower1_items_1):
                        for j_, cell in enumerate(row):
                            cell.health=400
                    for i_, row in enumerate(tower2_items_1):
                        for j_, cell in enumerate(row):
                            cell.health=400
                    for i_, row in enumerate(tower1_items_2):
                        for j_, cell in enumerate(row):
                            cell.health=400
                    for i_, row in enumerate(tower2_items_2):
                        for j_, cell in enumerate(row):
                            cell.health=400
                    for i_, row in enumerate(tower1_items_3):
                        for j_, cell in enumerate(row):
                            cell.health=400
                    for i_, row in enumerate(tower2_items_3):
                        for j_, cell in enumerate(row):
                            cell.health=400
                    for i in birds_group:
                        i.grav=False
                    Bird.chances=[4,4]
        if Bird.chances==[0,0] and (bomb2.vel_x==0) :
            Bird.chances=[4,4]
        gameover1=True
        gameover2=True
        for i_, row in enumerate(tower1_items_1):
            for j_, cell in enumerate(row):
                if tower1_items_1[i_][j_].health>0:
                    gameover1=False
        for i_, row in enumerate(tower2_items_1):
            for j_, cell in enumerate(row):
                if tower2_items_1[i_][j_].health>0:
                    gameover2=False
        if gameover1 or gameover2:
            displaymenu_=3
            for i_, row in enumerate(tower1_items_1):
                for j_, cell in enumerate(row):
                    cell.health=400
            for i_, row in enumerate(tower2_items_1):
                for j_, cell in enumerate(row):
                    cell.health=400
            for i_, row in enumerate(tower1_items_2):
                for j_, cell in enumerate(row):
                    cell.health=400
            for i_, row in enumerate(tower2_items_2):
                for j_, cell in enumerate(row):
                    cell.health=400
            for i_, row in enumerate(tower1_items_3):
                for j_, cell in enumerate(row):
                    cell.health=400
            for i_, row in enumerate(tower2_items_3):
                for j_, cell in enumerate(row):
                    cell.health=400
            for i in birds_group:
                i.grav=False
            Bird.chances=[4,4]
#-------------------------------------------------------------------------------------------
    if displaymenu_==3:
        if gameover1:
            screen.blit(game_over1_surface, (0, 0))
        elif gameover2:
            screen.blit(game_over2_surface, (0, 0))
        screen.blit(back_button,back_rect)
        if back_rect.collidepoint(mouse_pos):
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    displaymenu_=1
#quit mechanism-----------------------------------------------------------------------------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            power = False
#displayupdate------------------------------------------------------------------------------
    clock.tick(60)
    pygame.display.update()
    time+=1
#To quit the game---------------------------------------------------------------------------
pygame.quit()
exit()