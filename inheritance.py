import pygame
pygame.init()

screen = pygame.display.set_mode((800,500))
pygame.display.set_caption("Sprite Animation")
clock = pygame.time.Clock()

walk_1 = pygame.image.load("sprite_1.png")
walk_2 = pygame.image.load("Sprite_2.png")
walk_3 = pygame.image.load("Sprite_3.png")

walk_1 = pygame.transform.scale(walk_1, (150,150))
walk_2 = pygame.transform.scale(walk_2, (150,150))
walk_3 = pygame.transform.scale(walk_3, (150,150))

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = walk_3
        self.rect = self.image.get_rect()
        self.rectx = 300
        self.recty = 200
        self.speed = 5
        self.frame = 0
        self.walk_index = 0
    def update(self):
        keys = pygame.key.get_pressed()
        moving = False

        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
            moving = True

        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
            moving = True

        if keys[pygame.K_UP]:
            self.rect.y -= self.speed
            moving = True

        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed
            moving = True

        if moving:
            self.frame += 1

            if self.frame > 10:
                self.walk_index += 1
                self.frame = 0

                if self.walk_index > 1:
                    self.walk_index = 0

            if self.walk_index == 0:
                    self.image = walk_1

            else:
                    self.image = walk_2

        else:
                self.image = walk_3
                self.frame = 0
                self.walk_index = 0

player = Player()
all_sprites = pygame.sprite.Group()
all_sprites.add(player)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    all_sprites.update()
    screen.fill((200, 220, 255))
    all_sprites.draw(screen)
    pygame.display.update()
    clock.tick(60)
pygame.quit()