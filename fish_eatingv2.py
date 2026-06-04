import pygame, random,os
pygame.init()
screen = pygame.display.set_mode((800,800))
run = True
score = 0
food_amount = 40

class Block(pygame.sprite.Sprite):
    def __init__(self,color,width,height):
        super().__init__()
        self.image = pygame.Surface([width,height])
        self.image.fill(color)
        self.rect = self.image.get_rect()

block_group = pygame.sprite.Group()
all_sprites = pygame.sprite.Group()

for i in range(food_amount):
    food = Block("green",30,20)
    food.rect.x = random.randrange(750)
    food.rect.y = random.randrange(750)
    block_group.add(food)
    all_sprites.add(food)

fish = Block("red",40,30)
all_sprites.add(fish)
food.rect.x = 50
food.rect.y = 50

while run:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            run = False
    screen.fill("lightblue")
    pos = pygame.mouse.get_pos()
    fish.rect.x = pos[0]
    fish.rect.y = pos[1]
    all_sprites.draw(screen)

    fish_collide = pygame.sprite.spritecollide(fish, block_group, True,)
    for i in fish_collide:
        score += 1

    font = pygame.font.SysFont("arial",30)
    text = font.render("Score:"+ str(score),True,"red")
    screen.blit(text,(20,20))

    if score == food_amount:
        text_food = font.render("Food Is Finished",True,"red")
        screen.blit(text_food,(400,400))
    pygame.display.update()
