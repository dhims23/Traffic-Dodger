import pygame
from settings import *

class Player(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()

        # Tampilan mobil pemain (Kotak Biru)
        try:
            raw = pygame.image.load("assets/images/White Civic.png").convert_alpha()
            self.image = pygame.transform.scale(raw, (PLAYER_WIDTH, PLAYER_HEIGHT))
        except FileNotFoundError:
            self.image = pygame.Surface([PLAYER_WIDTH, PLAYER_HEIGHT])
            self.image.fill(PLAYER_COL)

        # Posisi awal: tengah bawah layar
        self.rect = self.image.get_rect()
        self.rect.centerx = SCREEN_WIDTH // 2
        self.rect.bottom = SCREEN_HEIGHT - 20

        # Mulai di jalur tengah
        self.lane = LANE_COUNT // 2
        self._snap_to_lane()

    def _snap_to_lane(self):
        # Hitung posisi X berdasarkan jalur saat ini
        self.rect.centerx = (self.lane * LANE_WIDTH) + (LANE_WIDTH // 2)

    def move_left(self):
        if self.lane > 0:
            self.lane -= 1
            self._snap_to_lane()

    def move_right(self):
        if self.lane < LANE_COUNT - 1:
            self.lane += 1
            self._snap_to_lane()
    
    def update(self):
        pass
