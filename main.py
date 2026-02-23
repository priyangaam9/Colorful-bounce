import pygame
import random
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Colourful bounce")
clock = pygame.time.Clock()
def random_color():
    return(
        random.randint(0,255),
        random.randint(0,255),
        random.randint(0,255)
    )
class Box(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image=pygame.Surface((80,80))
        self.color = random_color()
        self.image.fill(self.color)
        self.rect = self.image.get_rect(center=(WIDTH//2, HEIGHT//2))
        self.dx = 5
        self.dy = 5
    def update(self):  
        bounce = False
        self.rect.x+=self.dx
        self.rect.y+=self.dy
        if self.rect.left<= 0 or self.rect.right>= WIDTH:
            self.dx*=-1
            bounce = True
        if self.rect.top<= 0 or self.rect.bottom>= HEIGHT:
            self.dy*=-1
            bounce = True 
        if bounce:
            self.color=random_color()
            self.image.fill(self.color)
            return True
b=Box()
sprites=pygame.sprite.Group(b)

bg_color=random_color()
running=True
while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    if b.update():
        bg_color=random_color()
    screen.fill(bg_color)
    sprites.draw(screen)
    pygame.display.flip()
pygame.quit()

    

