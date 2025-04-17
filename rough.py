import pygame
pygame.init()
screen = pygame.display.set_mode((1200,800))
pygame.display.set_caption('Angry Birds Local Multiplayer')
clock = pygame.time.Clock()
title_image = pygame.image.load('Images/Angry-Birds-Logo-2010.png')
title_image_resize = pygame.transform.scale_by(title_image, 0.25) 
red_image = pygame.image.load('Images/Red.webp')
red_resized_image = pygame.transform.scale_by(red_image, 0.5)  # Half size
t=0
red_x=250
title_y=0
test_font = pygame.font.Font('Fonts/White Beach.otf', 100)
text= test_font.render('gaand',True,'green')
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    
    screen.blit(red_resized_image,(red_x,400))
    screen.blit(title_image_resize,(100,title_y))
    screen.blit(text,(500,600))
    if (t%100)<50:
        red_x+=1
        title_y+=1
    else:
        red_x-=1
        title_y-=1
    pygame.display.update()
    clock.tick(60)
    t+=1