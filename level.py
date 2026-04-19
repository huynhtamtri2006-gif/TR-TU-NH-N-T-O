import pygame
from settings import *

# Bản đồ trò chơi (1: Tường, 0: Đường trống, P: Player, H: Đích, E: Quái vật, X: EXP, M: Máu)
LEVEL_MAP = [
    "111111111111111111111111111111",
    "1P00000M00100000000M0000100001",
    "101111011010111111011110101101",
    "10100101000010000101000E001001",
    "1010E10101111011010101111110X1",
    "10000001000X001000000100000001",
    "111011111111011011111101111101",
    "100010M00000010010000001E0X101",
    "101110111101110110111111110101",
    "1010001E00000101000X0000000001",
    "101011110111010111011111111111",
    "10000000E1M00000010100000000M1",
    "111111011101111100010111101101",
    "100E01010001X0E11101010E001001",
    "101101010111010000010101111011",
    "101M00010100011101110101X01001",
    "1011111101011100000100010010E1",
    "1000X0100001M00111011111011101",
    "1111000011110111X000M00000000H",
    "111111111111111111111111111111"
]

# Bản đồ thứ 2 - Chế độ AI CHƠI (cùng ký hiệu, layout khác)
LEVEL_MAP_2 = [
    "111111111111111111111111111111",
    "1P000000M001000E000100M0E00001",
    "101111011101011011101110111101",
    "10000010001001000100100010E001",
    "111011101111011101111011101111",
    "10001000001000100000100000X001",
    "101110111011101110111011101101",
    "1E00100M0010E0M00010E010M00001",
    "111110111111110111111111011111",
    "10000010E001000001E0010000M001",
    "101111101011111110101011110101",
    "10M00000010000M0000010M000E001",
    "111011111110111011111110111101",
    "10E010E0000100E010001010E00101",
    "101101010111010000010101111011",
    "10M000010100011101110101X01001",
    "1011111101011100000100010010E1",
    "1000X0100001M00111011111011101",
    "1000100011110000X001M00000000H",
    "111111111111111111111111111111"
]

class Wall(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.groups = game.all_sprites, game.walls
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.game = game
        self.image = self.game.wall_img
        self.rect = self.image.get_rect()
        self.x = x
        self.y = y
        self.rect.x = x * TILESIZE
        self.rect.y = y * TILESIZE

class House(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.groups = game.all_sprites, game.houses
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.game = game
        # Dùng ảnh đích kho báu
        self.image = self.game.treasure_img
        self.rect = self.image.get_rect()
        self.x = x
        self.y = y
        self.rect.x = x * TILESIZE
        self.rect.y = y * TILESIZE

class ExpBottle(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.groups = game.all_sprites, game.exp_bottles
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.game = game
        self.image = self.game.exp_potion_img
        self.rect = self.image.get_rect()
        self.x = x
        self.y = y
        self.rect.center = (x * TILESIZE + TILESIZE/2, y * TILESIZE + TILESIZE/2)

class HpBottle(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.groups = game.all_sprites, game.hp_bottles
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.game = game
        self.image = self.game.hp_potion_img
        self.rect = self.image.get_rect()
        self.x = x
        self.y = y
        self.rect.center = (x * TILESIZE + TILESIZE/2, y * TILESIZE + TILESIZE/2)
