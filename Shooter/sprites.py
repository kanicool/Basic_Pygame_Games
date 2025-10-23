import pygame
import random
from decimal import Decimal

pygame.init()
# pygame.mixer.init()

class Bullet(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("images/Circle.png").convert()
        self.image.set_colorkey((255, 255, 255))
        self.image = pygame.transform.scale(self.image, (15, 15))
        self.rect = self.image.get_rect()
        self.rect.centerx = pygame.mouse.get_pos()[0]
        self.rect.centery = pygame.mouse.get_pos()[1]
        self.speed = -10

    def update(self):
        self.rect.y += self.speed
        if self.rect.bottom < 0:
            self.kill()


class Plane(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()

        self.image = pygame.image.load("images/plane.png")
        self.image = pygame.transform.scale(self.image, (40, 40))
        self.image.set_colorkey((255, 255, 255))
        self.rect = self.image.get_rect()

    def update(self):
        self.rect.center = pygame.mouse.get_pos()

    def shoot(self):
        return Bullet()


class Meteorite(pygame.sprite.Sprite):

    def __init__(self, speed_multiplier=6):
        super().__init__()
        self.size = random.randint(50, 200)
        self.health = round(self.size / 100)
        if self.health == 1:
            self.image = pygame.image.load("images/rockkk1.png")
        else:
            self.image = pygame.image.load("images/rockkk.png")

        self.image.set_colorkey((255, 255, 255))

        self.image = pygame.transform.scale(self.image, (self.size, self.size))
        self.image.set_colorkey((255, 255, 255))
        self.rect = self.image.get_rect()

        x = random.randint(50, 750)
        self.rect.centerx = x
        self.rect.centery = -50
        self.speed = (100 / self.size) * speed_multiplier

        self.points = Decimal(100) / Decimal(self.size)
        self.points = self.points.quantize(Decimal('0.1'))

        self.hearts_decrease = Decimal(self.size) / Decimal(100)
        self.hearts_decrease = self.hearts_decrease.quantize(Decimal('0.1'))

    def decrease_health(self, damage):
        self.health -= damage
        if self.health == 1:
            self.image = pygame.image.load("images/rockkk1.png")
            self.size /= 2
            self.image = pygame.transform.scale(self.image,
                                                (self.size, self.size))
            self.image.set_colorkey((255, 255, 255))
            self.speed = (100 / self.size) * 6

            self.points = Decimal(100) / Decimal(self.size)
            self.points = self.points.quantize(Decimal('0.1'))

        else:
            self.kill()

    def update(self):
        self.rect.y += self.speed


class Boundary(pygame.sprite.Sprite):

    def __init__(self, x, y, width, height):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.set_alpha(0)
        self.rect = self.image.get_rect(x=x, y=y)
