import pygame

# === LAYAR ===
# lebar layar
SCREEN_WIDTH = 480
# Tinggi Layar
SCREEN_HEIGHT = 700
# fps
FPS = 60
TITLE = "Traffic Dodger"


# === WARNA ===
# Warna Aspal
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (80, 80, 80)

# Garis kuning tengah
ROAD_LINE = (200, 200, 0)

# Biru - mobil pemain
PLAYER_COL = (30, 144, 255)
# Putih - teks HUD
TEXT_COL = (255, 255, 255)


# === PEMAIN ===
# lebar sprite mobil (px)
PLAYER_WIDTH = 80
# Tinggi sprite mobil pemain (px)
PLAYER_HEIGHT = 120
# Kecepatan gerak kiri/kanan (per frame)
PLAYER_SPEED = 6


# === MUSUH === 
# Kecepatan awal musuh
ENEMY_SPEED_INIT = 6
# Kecepatan max
ENEMY_SPEED_MAX = 15
# spawn tiap N frame  (makin kecil semakin sering)
ENEMY_SPAWN_RATE = 90

# === VARIASI MUSUH ===
ENEMY_TYPES = {
    'Black Musclecar': {
        'width':75,
        'height': 100,
    },
    'Brown Jeep': {
        'width': 90,
        'height': 105,
    },
    'Green BoxTruck': {
        'width': 110,
        'height': 150,
    },
    'White Bus': {
        'width': 150,
        'height': 175,
    }
}

# === SISTEM KESULITAN ===
# naik level tiap 10 poin
SCORE_PER_LEVEL = 10
# tambah kecepatan per level
SPEED_INCREMENT = 0.75
# spawn makin cepat per level (frame)
SPAWN_DECREMENT = 5
# batas minimun spawn rate
SPAWN_RATE_MIN = 30

# === MULTI SPAWN ===
MULTI_SPAWN_TRESHOLDS = {
    30: 2,  # Score 30 ke atas spawn 2
    60: 3,  # Score 60 ke atas spawn 3
}

# === JALUR ===
LANE_COUNT = 4
LANE_WIDTH = SCREEN_WIDTH // LANE_COUNT

# === SCORE ===
# file penyimpanan score tertinggi
HIGH_SCORE_FILE = "highscore.json"
