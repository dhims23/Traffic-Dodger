import pygame
import random
import json
import os
from settings import *
from player import Player
from obstacle import Obstacle

class Game:

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 36)
        self.high_score = self._load_high_score()
        self.running = True
    
    def new_game(self):
        # Resset semua state untuk game baru
        self.all_sprites = pygame.sprite.Group()
        self.obstacles = pygame.sprite.Group()
        self.player = Player()
        self.all_sprites.add(self.player)

        self.score = 0
        self.level = 1
        self.enemy_speed = ENEMY_SPEED_INIT
        self.spawn_rate = ENEMY_SPAWN_RATE
        self.frame_count = 0
        self.game_over = False
    
    def run(self):
        self.new_game()
        while self.running:
            self.clock.tick(FPS)
            self._handle_events()
            if not self.game_over:
                self._update()
            self._draw()

# --------------------
# EVENT HANDLING
# --------------------

    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:
                if not self.game_over:
                    if event.key in (pygame.K_LEFT, pygame.K_a):
                        self.player.move_left()
                    if event.key in (pygame.K_RIGHT, pygame.K_d):
                        self.player.move_right()
            
                else:
                    if event.key in (pygame.K_r, pygame.K_SPACE):
                        self.new_game()

# --------------------
# UPDATE (LOGIC)
# --------------------

    def _update(self):
        self.frame_count += 1

        if self.frame_count % self.spawn_rate == 0:
            self._spawn_obstacle()

        self.all_sprites.update()

        # Cek musuh mana yg lolos, lalu hilang
        for obs in list(self.obstacles):
            if obs.rect.top >= SCREEN_HEIGHT:
                self.score += 1
                self._update_difficulty()
                obs.kill()

        # Cek tabrakan
        if pygame.sprite.spritecollideany(self.player, self.obstacles):
            self.game_over = True
            if self.score > self.high_score:
                self.high_score = self.score
                self._save_high_score()

    def _spawn_obstacle(self):
        # Tentukan jumlah spawn berdasar score saat ini
        count = 1
        for threshold, amount in sorted(MULTI_SPAWN_TRESHOLDS.items()):
            if self.score >= threshold:
                count = amount
        # Jalur acak tanpa duplikat
        lanes = random.sample(range(LANE_COUNT), min(count, LANE_COUNT))

        for lane in lanes:
            obs = Obstacle(self.enemy_speed)
            self.all_sprites.add(obs)
            self.obstacles.add(obs)

    def _update_difficulty(self):
        new_level = self.score // SCORE_PER_LEVEL + 1
        if new_level > self.level:
            self.level = new_level
            self.enemy_speed = min(
                ENEMY_SPEED_INIT + (self.level - 1) * SPEED_INCREMENT,
                ENEMY_SPEED_MAX
            )
            self.spawn_rate = max(
                ENEMY_SPAWN_RATE - (self.level - 1) * SPAWN_DECREMENT,
                SPAWN_RATE_MIN
            )

# --------------------
# TAMPILAN
# --------------------

    def _draw(self):
        self.screen.fill(GRAY)
        self._draw_road()
        self.all_sprites.draw(self.screen)
        self._draw_hud()
        if self.game_over:
            self._draw_game_over()
        pygame.display.flip()

    def _draw_road(self):
        # Garis pembatas Jalur
        for i in range(1, LANE_COUNT):
            x = i * LANE_WIDTH
            pygame.draw.line(self.screen, ROAD_LINE, (x, 0), (x, SCREEN_HEIGHT), 2)

    def _draw_hud(self):
        score_text = self.font.render(f"Score: {self.score}", True, TEXT_COL)
        hi_text = self.font.render(f"Best: {self.high_score}", True, TEXT_COL)
        self.screen.blit(score_text, (10, 10))
        self.screen.blit(hi_text, (10, 40))

    def _draw_game_over(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        self.screen.blit(overlay, (0, 0))

        title = self.font.render("GAME OVER", True, WHITE)
        score = self.font.render(f"Score: {self.score}", True, WHITE)
        restart = self.font.render("R / Space untuk main lagi", True, WHITE)

        self.screen.blit(title,   (SCREEN_WIDTH // 2 - title.get_width() // 2,   260))
        self.screen.blit(score,   (SCREEN_WIDTH // 2 - score.get_width() // 2,   310))
        self.screen.blit(restart, (SCREEN_WIDTH // 2 - restart.get_width() // 2, 360))

# --------------------
# HIGH SCORE
# --------------------

    def _load_high_score(self):
        if os.path.exists(HIGH_SCORE_FILE):
            with open(HIGH_SCORE_FILE, 'r') as f:
                return json.load(f).get('high score', 0)
        return 0

    def _save_high_score(self):
        with open(HIGH_SCORE_FILE, 'w') as f:
            json.dump({'high score': self.high_score}, f)

