import pygame, random, os
pygame.init()

screen_width = 800
screen_height = 800
screen = pygame.display.set_mode((screen_width,screen_height))

run = True
score = 0
food_amount = 40
fish_width = 40
fish_height = 30

class Block(pygame.sprite.Sprite):
    def __init__(self,color,width,height):
        super().__init__()
        self.image = pygame.Surface([width,height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
    def reset_pos(self):
        self.rect.y = random.randrange(0,screen_height)
        self.rect.x = random.randrange(0,screen_width)
    def update(self):
        self.rect.y += 1
        if self.rect.y > 790:
            self.reset_pos()

block_group = pygame.sprite.Group()
poison_group = pygame.sprite.Group()
all_sprites = pygame.sprite.Group()

for i in range(food_amount):
    food = Block("green",30,20)
    food.rect.x = random.randrange(750)
    food.rect.y = random.randrange(750)
    block_group.add(food)
    all_sprites.add(food)

poison = Block("purple",30,20)
poison.rect.x = random.randrange(750)
poison.rect.y = random.randrange(750)
poison_group.add(poison)
all_sprites.add(poison)

fish = Block("red",fish_width,fish_height)
all_sprites.add(fish)
fish.rect.x = 50
fish.rect.y = 50

while run:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            run = False

    screen.fill("lightblue")
    all_sprites.update()
    pos = pygame.mouse.get_pos()
    fish.rect.x = pos[0]
    fish.rect.y = pos[1]

    fish_collide = pygame.sprite.spritecollide(fish, block_group, True)
    for i in fish_collide:
        score += 1
        i.reset_pos()
        fish_width += 1
        fish_height += 1
        fish.image = pygame.Surface([fish_width, fish_height])
        fish.image.fill("red")

    poison_collide = pygame.sprite.spritecollide(fish, poison_group, False)
    if poison_collide:
        run = False

    all_sprites.draw(screen)

    font = pygame.font.SysFont("arial",30)
    text = font.render("Score:"+ str(score),True,"red")
    screen.blit(text,(20,20))

    if score == food_amount:
        text_food = font.render("Food Is Finished",True,"red")
        screen.blit(text_food,(400,400))
        

    pygame.display.update()

pygame.quit()