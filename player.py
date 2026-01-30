import pygame
from constants import TILE_SIZE, COLOR_PLAYER


class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE * 0.8, TILE_SIZE * 0.9))
        self.image.fill(COLOR_PLAYER)
        self.rect = self.image.get_rect(topleft=(x, y))

        self.vx = 0
        self.vy = 0
        self.speed = 5
        self.jump_strength = -12
        self.gravity = 0.6

        self.on_ground = False

    def handle_input(self, keys):
        self.vx = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vx = -self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vx = self.speed
        if (keys[pygame.K_UP] or keys[pygame.K_w] or keys[pygame.K_SPACE]) and self.on_ground:
            self.vy = self.jump_strength
            self.on_ground = False

    def apply_gravity(self):
        self.vy += self.gravity
        if self.vy > 20:
            self.vy = 20

    def update(self, tiles):
        # Horizontal movement
        self.rect.x += self.vx
        collided = pygame.sprite.spritecollide(self, tiles, False)
        for tile in collided:
            if self.vx > 0:
                self.rect.right = tile.rect.left
            elif self.vx < 0:
                self.rect.left = tile.rect.right

        # Vertical movement
        self.apply_gravity()
        self.rect.y += int(self.vy)
        collided = pygame.sprite.spritecollide(self, tiles, False)
        self.on_ground = False
        for tile in collided:
            if self.vy > 0:
                self.rect.bottom = tile.rect.top
                self.vy = 0
                self.on_ground = True
            elif self.vy < 0:
                self.rect.top = tile.rect.bottom
                self.vy = 0
