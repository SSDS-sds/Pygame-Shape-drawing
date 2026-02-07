import pygame

pygame.init()
screen = pygame.display.set_mode((600,600))
screen.fill(("#D295BF")) 
pygame.display.update()

class Circle:
    def __init__(self, width, radius, color, pos):
        self.width = width
        self.radius = radius
        self.color = color
        self.pos = pos
        self.display = screen
    def draw(self):
        self.circle = pygame.draw.circle(
            self.display,
            self.color,
            self.pos,
            self.radius,
            self.width
        )
    def grow(self, r):
        self.radius += r
        self.circle = pygame.draw.circle(
            self.display,
            self.color,
            self.pos,
            self.radius,
            self.width
        )

circle = Circle(0,15,"#FFD275",(300,300))
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            screen.fill(("#D295BF")) 
            circle.draw()
            pygame.display.update()
        elif event.type == pygame.MOUSEBUTTONUP:
            screen.fill(("#D295BF"))
            circle.grow(5)
            pygame.display.update()
pygame.quit()