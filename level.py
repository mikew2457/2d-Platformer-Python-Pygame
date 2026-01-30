import os
import pygame
from constants import TILE_SIZE, COLOR_TILE
from collectibles import Collectible
from enemy import Enemy


class Tile(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(COLOR_TILE)
        self.rect = self.image.get_rect(topleft=(x, y))


class Level:
    def __init__(self, path):
        self.tile_group = pygame.sprite.Group()
        self.collectible_group = pygame.sprite.Group()
        self.enemy_group = pygame.sprite.Group()
        self.player_start = None
        self.width = 0
        self.height = 0
        self._load_from_file(path)

    def _load_from_file(self, path):
        if not os.path.exists(path):
            raise FileNotFoundError(path)
        with open(path, "r") as f:
            lines = [line.rstrip("\n") for line in f.readlines()]

        self.height = len(lines) * TILE_SIZE
        self.width = max((len(line) for line in lines), default=0) * TILE_SIZE

        for row_idx, line in enumerate(lines):
            for col_idx, ch in enumerate(line):
                x = col_idx * TILE_SIZE
                y = row_idx * TILE_SIZE
                if ch == '#':
                    self.tile_group.add(Tile(x, y))
                elif ch == 'P':
                    # player start
                    self.player_start = (x, y)
                elif ch == 'C':
                    self.collectible_group.add(Collectible(x, y))
                elif ch == 'E':
                    self.enemy_group.add(Enemy(x, y))

        # store the initial collectible count for HUD/level logic
        self.total_collectibles = len(self.collectible_group)
