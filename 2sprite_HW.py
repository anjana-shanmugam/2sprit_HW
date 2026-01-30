import pygame

pygame.init()

screen=pygame.display.set_mode((500,500))
blue=(255,255,0)
screen.fill((255,255,255))

pygame.draw.rect(screen,blue,(100,200,100,100))
pygame.draw.rect(screen,blue,(310,310,100,100))

pygame.display.update()

exit=False

while not exit:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit=True
            
            pygame.quit()