import pygame
from constants import TILE_SIZE


class Collectible(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        size = TILE_SIZE // 2
        self.image = pygame.Surface((size, size), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (255, 215, 0), (size // 2, size // 2), size // 2)
        # center inside the tile
        cx = x + TILE_SIZE // 2
        cy = y + TILE_SIZE // 2
        self.rect = self.image.get_rect(center=(cx, cy))
