import pygame
from constants import TILE_SIZE


class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        w = int(TILE_SIZE * 0.9)
        h = int(TILE_SIZE * 0.9)
        self.image = pygame.Surface((w, h))
        self.image.fill((30, 30, 200))
        self.rect = self.image.get_rect(topleft=(x, y))

        self.vx = 2
        self.vy = 0
        self.gravity = 0.6

    def apply_gravity(self):
        self.vy += self.gravity
        if self.vy > 20:
            self.vy = 20

    def update(self, tiles):
        # Horizontal
        self.rect.x += self.vx
        collided = pygame.sprite.spritecollide(self, tiles, False)
        for tile in collided:
            if self.vx > 0:
                self.rect.right = tile.rect.left
                self.vx *= -1
            elif self.vx < 0:
                self.rect.left = tile.rect.right
                self.vx *= -1

        # Vertical
        self.apply_gravity()
        self.rect.y += int(self.vy)
        collided = pygame.sprite.spritecollide(self, tiles, False)
        for tile in collided:
            if self.vy > 0:
                self.rect.bottom = tile.rect.top
                self.vy = 0
            elif self.vy < 0:
                self.rect.top = tile.rect.bottom
                self.vy = 0
