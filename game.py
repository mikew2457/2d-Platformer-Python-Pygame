import pygame
import os
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, TILE_SIZE, COLOR_BG
from level import Level
from player import Player


SCORE_COLOR = (0, 0, 0)


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("2D Platformer")
        self.clock = pygame.time.Clock()

        self.levels_dir = os.path.join(os.path.dirname(__file__), "levels")
        self.level_index = 1
        self.load_level(self.level_index)

        self.font = pygame.font.Font(None, 36)
        self.score = 0
        self.running = True

    def load_level(self, index):
        path = os.path.join(self.levels_dir, f"level{index}.txt")
        self.level = Level(path)
        start = self.level.player_start or (TILE_SIZE, TILE_SIZE)
        self.player = Player(start[0], start[1])

        self.camera_x = 0
        self.camera_y = 0

    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    self.running = False

            keys = pygame.key.get_pressed()
            self.player.handle_input(keys)
            self.player.update(self.level.tile_group)

            # update enemies
            for enemy in list(self.level.enemy_group):
                enemy.update(self.level.tile_group)

            # collect collectibles
            collected = pygame.sprite.spritecollide(self.player, self.level.collectible_group, True)
            if collected:
                self.score += len(collected)

            # if all collectibles are collected, advance to next level
            if len(self.level.collectible_group) == 0:
                next_index = self.level_index + 1
                next_path = os.path.join(self.levels_dir, f"level{next_index}.txt")
                if os.path.exists(next_path):
                    self.level_index = next_index
                    self.load_level(self.level_index)
                else:
                    # no more levels -> wrap back to level 1
                    self.level_index = 1
                    self.load_level(self.level_index)

            # enemy collision handling: stomp kills enemy, side/bottom hits reset player
            enemy_hits = pygame.sprite.spritecollide(self.player, self.level.enemy_group, False)
            for enemy in enemy_hits:
                # if player is falling onto enemy (simple test using vy and overlap), stomp
                overlap_from_top = (self.player.vy > 0) and ((self.player.rect.bottom - enemy.rect.top) < 12)
                if overlap_from_top:
                    enemy.kill()
                    self.score += 1
                    # bounce the player upward slightly
                    try:
                        self.player.vy = self.player.jump_strength / 1.5
                    except Exception:
                        self.player.vy = -8
                else:
                    # hit from side or below - reset player to start
                    start = self.level.player_start or (TILE_SIZE, TILE_SIZE)
                    self.player.rect.topleft = start
                    self.player.vx = 0
                    self.player.vy = 0
                    break

            # if player falls below level boundary, treat as death and reset
            if self.player.rect.top > self.level.height:
                start = self.level.player_start or (TILE_SIZE, TILE_SIZE)
                self.player.rect.topleft = start
                self.player.vx = 0
                self.player.vy = 0

            # simple camera follow
            self.camera_x = self.player.rect.centerx - SCREEN_WIDTH // 2
            self.camera_y = self.player.rect.centery - SCREEN_HEIGHT // 2

            self.draw()

        pygame.quit()

    def draw(self):
        self.screen.fill(COLOR_BG)

        offset = pygame.Vector2(self.camera_x, self.camera_y)

        for tile in self.level.tile_group:
            rect = tile.rect.move(-offset.x, -offset.y)
            self.screen.blit(tile.image, rect)

        for col in self.level.collectible_group:
            rect = col.rect.move(-offset.x, -offset.y)
            self.screen.blit(col.image, rect)

        for enemy in self.level.enemy_group:
            rect = enemy.rect.move(-offset.x, -offset.y)
            self.screen.blit(enemy.image, rect)

        player_rect = self.player.rect.move(-offset.x, -offset.y)
        self.screen.blit(self.player.image, player_rect)

        # HUD
        text = self.font.render(f"Score: {self.score}", True, SCORE_COLOR)
        self.screen.blit(text, (10, 10))
        lvl = self.font.render(f"Level: {self.level_index}", True, SCORE_COLOR)
        self.screen.blit(lvl, (10, 40))
        # collectibles remaining / total
        total = getattr(self.level, 'total_collectibles', 0)
        remaining = len(self.level.collectible_group)
        collected = total - remaining
        coll = self.font.render(f"Collectibles: {collected}/{total}", True, SCORE_COLOR)
        self.screen.blit(coll, (10, 70))

        pygame.display.flip()
