import pygame
import random
from settings import *

class Obstacle(pygame.sprite.Sprite):

    def __init__(self, speed, lane=None):
        super().__init__()

        # 1. Pilih tipe kendaraan secara acak dari settings
        self.type_name = random.choice(list(ENEMY_TYPES.keys()))
        self.stats = ENEMY_TYPES[self.type_name]

        # 2. Ambil ukuran dan warna berdasarkan tipe yang terpilih
        width = self.stats['width']
        height = self.stats['height']

        # 3. Load PNG
        try:
            raw = pygame.image.load(f"assets/images/{self.type_name}.png").convert_alpha()
            self.image = pygame.transform.scale(raw, (width, height))
        except FileNotFoundError:
            self.image = pygame.Surface([width, height])
            self.image.fill((200, 50, 50))

        # 4. Atur posisi muncul (Logika lajur tetap sama)
        self.lane = lane if lane is not None else random.randint(0, LANE_COUNT - 1)
        self.rect = self.image.get_rect()
        self.rect.centerx = (self.lane * LANE_WIDTH) + (LANE_WIDTH // 2)
        
        # Siasat agar bus/truk yang panjang tidak mendadak muncul di layar
        self.rect.bottom = 0

        # Kecepatan tetap dikontrol dari game.py
        self.speed = speed
    
    def update(self):
        # Bergerak ke bawah setiap frame
        self.rect.y += self.speed