import pygame
TITLE = pygame.display.set_caption("the growing circle and drawing")
screen = pygame.display.set_mode((650,650))
red = (255,0,0)
green = (0,255,0)
blue = (0,0,255)
white = (255,255,255)
black = (0,0,0)
yellow = (255,255,0)

class My_circle():
    def __init__(self,color,pos,radius,width=0):
        self.color = color
        self.pos = pos
        self.radius = radius
        self.width = width
        self.screen = screen

    def draw(self):
        pygame.draw.circle(self.screen,
                           self.color,
                           self.pos,
                           self.radius,
                           self.width)

    def grow(self,x):
        self.radius = self.radius + x
        pygame.draw.circle(self.screen,
                           self.color,
                           self.pos,
                           self.radius,
                           self.width)

pos = (325,325)
radius = 50
width = 2

#creating object
red_circle = My_circle(red,pos,radius + 40, 0)
yellow_circle = My_circle(yellow,pos,radius + 20,2)
green_circle = My_circle(green,pos,radius+10, 0)
blue_circle = My_circle(blue,pos,radius + 7,2)





running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            red_circle.draw()
            yellow_circle.draw()
            blue_circle.draw()
            green_circle.draw()
            pygame.display.update() 

        elif event.type == pygame.MOUSEBUTTONUP:
            red_circle.grow(4)
            yellow_circle.grow(4)
            blue_circle.grow(4)
            green_circle.grow(4)
            pygame.display.update()
        elif event.type == pygame.MOUSEMOTION:
            pos = pygame.mouse.get_pos()
            b_circle = My_circle(blue,pos,5)
            b_circle.draw()
            pygame.display.update()



