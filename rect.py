import pygame

pygame.init()
screen = pygame.display.set_mode((600,600))
screen.fill(("#F6CC11")) 
pygame.display.update()

class Rect:
    def __init__(self, width, height, color, pos):
        self.width = width
        self.height = height
        self.color = color
        self.pos = pos
        self.display = screen
    def draw(self):
        self.rect = pygame.draw.rect(
            self.display,
            self.color,
            (self.pos[0],
            self.pos[1],
            self.width,
            self.height))
   
    def grow(self, s):
        self.height += s
        self.width += s
        self.rect = pygame.draw.rect(
            self.display,
            self.color,
            (self.pos[0],
            self.pos[1],
            self.width,
            self.height))

rect = Rect(50,21,"#9E788F", (100,100))
while True:
    for event in  pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            screen.fill(("#F6CC11"))
            rect.draw()
            pygame.display.update()
        elif event.type == pygame.MOUSEBUTTONUP:
            screen.fill(("#F6CC11"))
            rect.grow(1)
            pygame.display.update()
pygame.quit()



    