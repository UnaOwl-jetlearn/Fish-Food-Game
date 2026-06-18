import pygame, random

pygame.init()

screen = pygame.display.set_mode((800, 800))
run = True
score = 0
food_amount = 40


class Food(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.image.load("fish_game/images/food.png")
        self.image = pygame.transform.scale(self.image, (60, 40))
        self.rect = self.image.get_rect()

    def reset_pos(self):
        self.rect.x = random.randint(0, 750)
        self.rect.y = random.randint(-100, -10)

    def update(self):
        self.rect.y += 1

        if self.rect.y > 800:
            self.reset_pos()


class Poison(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.image.load("fish_game/images/poison.png")
        self.image = pygame.transform.scale(self.image, (60, 40))
        self.rect = self.image.get_rect()

    def reset_pos(self):
        self.rect.x = random.randint(0, 750)
        self.rect.y = random.randint(-100, -10)

    def update(self):
        self.rect.y += 1

        if self.rect.y > 800:
            self.reset_pos()


class Fish(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.image.load("fish_game/images/fish.png")
        self.image = pygame.transform.scale(self.image, (80, 60))
        self.rect = self.image.get_rect()


food_group = pygame.sprite.Group()
poison_group = pygame.sprite.Group()
all_sprites = pygame.sprite.Group()

for i in range(food_amount):
    item = Food()
    item.rect.x = random.randint(0, 750)
    item.rect.y = random.randint(0, 750)

    food_group.add(item)
    all_sprites.add(item)

poison = Poison()
poison.rect.x = random.randint(0, 750)
poison.rect.y = random.randint(0, 750)

poison_group.add(poison)
all_sprites.add(poison)

fish = Fish()
fish.rect.x = 50
fish.rect.y = 50

all_sprites.add(fish)

while run:
    screen.fill("lightblue")

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    all_sprites.update()

    pos = pygame.mouse.get_pos()
    fish.rect.x = pos[0]
    fish.rect.y = pos[1]

    food_list = pygame.sprite.spritecollide(fish, food_group, True)

    for item in food_list:
        score += 1

    poison_list = pygame.sprite.spritecollide(fish, poison_group, False)

    if poison_list:
        run = False

    all_sprites.draw(screen)

    font = pygame.font.SysFont("arial", 30)
    score_text = font.render("Score: " + str(score), True, "red")
    screen.blit(score_text, (20, 20))

    if score == food_amount:
        win_text = font.render("Food Is Finished", True, "red")
        screen.blit(win_text, (280, 400))

    pygame.display.update()

pygame.quit()