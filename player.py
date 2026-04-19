import pygame
import math
from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.groups = game.all_sprites
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.game = game
        self.facing = (0, 1) # Mặc định đầu game hướng xuống
        if hasattr(game, 'hero_images'):
            self.original_image = game.hero_images.get(self.facing, game.hero_img)
        else:
            self.original_image = game.hero_img
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect()
        
        self.x = x
        self.y = y
        self.pixel_x = float(x * TILESIZE)
        self.pixel_y = float(y * TILESIZE)
        self.rect.x = self.pixel_x
        self.rect.y = self.pixel_y
        
        self.moving = False
        self.speed = 220.0
        self.move_progress = 0.0

        self.hp = 100
        self.max_hp = 100
        self.exp = 0
        self.max_exp = 50
        self.level = 1
        self.atk = 20
        self.last_attack_time = 0


    def gain_exp(self, amount):
        self.exp += amount
        if self.exp >= self.max_exp:
            self.exp -= self.max_exp
            self.level += 1
            self.max_exp = int(self.max_exp * 1.5)
            self.atk += 10 # Chỉ dùng EXP để cường hoá sức tấn công

    def attack(self):
        now = pygame.time.get_ticks()
        if now - self.last_attack_time > 300: 
            self.last_attack_time = now
            
            # Phát âm thanh chém
            if hasattr(self.game, 'slash_sound'):
                self.game.slash_sound.play()
                
            for enemy in self.game.enemies:
                dist = math.hypot(self.rect.centerx - enemy.rect.centerx, self.rect.centery - enemy.rect.centery)
                if dist < TILESIZE * 1.5: # Thu hẹp tầm chém lại tương đương 1 ô rưỡi
                    enemy.take_damage(self.atk)

    def move(self, dx=0, dy=0):
        if not self.moving:
            if dx != 0 or dy != 0:
                new_facing = (dx, dy)
                if new_facing != self.facing:
                    self.facing = new_facing
                    if hasattr(self.game, 'hero_images'):
                        self.original_image = self.game.hero_images.get(self.facing, self.game.hero_img)
            if not self.collide_with_walls(dx, dy):
                self.x += dx
                self.y += dy
                self.moving = True

    def collide_with_walls(self, dx=0, dy=0):
        new_x = self.x + dx
        new_y = self.y + dy
        # Không cho phép đi xuyên khỏi giới hạn màn hình
        if new_x < 0 or new_x >= WIDTH // TILESIZE or new_y < 0 or new_y >= HEIGHT // TILESIZE:
            return True
            
        for wall in self.game.walls:
            if wall.x == new_x and wall.y == new_y:
                return True
        return False

    def get_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.move(dx=-1)
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.move(dx=1)
        elif keys[pygame.K_UP] or keys[pygame.K_w]:
            self.move(dy=-1)
        elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.move(dy=1)

    def update(self):
        if not self.moving:
            # Chỉ đọc bàn phím khi ở chế độ người chơi
            if self.game.game_mode != "ai":
                self.get_input()
            
        target_x = self.x * TILESIZE
        target_y = self.y * TILESIZE
        
        now = pygame.time.get_ticks()
        angle = 0
        current_base_image = self.original_image
        
        if self.pixel_x != target_x or self.pixel_y != target_y:
            self.moving = True
            dx = target_x - self.pixel_x
            dy = target_y - self.pixel_y
            dist = math.hypot(dx, dy)
            
            # Cấu trúc chu kỳ đi bộ: 1 ô (TILESIZE) bằng 2 nhịp bước chân
            cycle = (self.move_progress * math.pi) / (TILESIZE / 2.0)
            
            # Vận tốc nhấp nhả: chậm lúc đặt chân (nghiêng lớn), nhanh lúc sải bước (thẳng người)
            current_speed = self.speed * (0.4 + 0.9 * abs(math.sin(cycle)))
            step = current_speed * self.game.dt
            
            if step >= dist:
                self.pixel_x = target_x
                self.pixel_y = target_y
                self.moving = False
            else:
                self.pixel_x += (dx / dist) * step
                self.pixel_y += (dy / dist) * step
                self.move_progress += step
                
            # Đảo trụ hai bên (nghiêng vai đổi trọng tâm)
            angle = math.cos(cycle) * 8
        else:
            self.moving = False
            self.move_progress = 0
            
        if now - self.last_attack_time < 150:
            tint_image = current_base_image.copy()
            tint_image.fill((100, 255, 100), special_flags=pygame.BLEND_MULT)
            self.image = pygame.transform.rotate(tint_image, angle)
        elif now - self.game.player_last_damage_time < 300:
            tint_image = current_base_image.copy()
            tint_image.fill((255, 100, 100), special_flags=pygame.BLEND_MULT)
            self.image = pygame.transform.rotate(tint_image, angle)
        else:
            self.image = pygame.transform.rotate(current_base_image, angle)

        self.rect = self.image.get_rect()
        self.rect.center = (self.pixel_x + TILESIZE/2, self.pixel_y + TILESIZE/2)
