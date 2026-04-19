import pygame
import random
import math
import heapq
from settings import *


# ── A* Pathfinding ──────────────────────────────────────────────────────────

def heuristic(a, b):
    """Manhattan distance heuristic cho lưới ô vuông."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(walls_set, grid_w, grid_h, start, goal):
    """
    Tìm đường từ start→goal trên lưới ô vuông bằng thuật toán A*.
    Trả về list các ô [(x,y), ...] từ ô kế start đến goal.
    Trả về [] nếu không tìm được đường.
    """
    if start == goal:
        return []

    open_set = []
    heapq.heappush(open_set, (0, start))
    came_from = {}
    g_score = {start: 0}

    while open_set:
        _, current = heapq.heappop(open_set)

        if current == goal:
            # Xây lại đường đi
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.reverse()
            return path

        for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nb = (current[0] + dx, current[1] + dy)
            if nb[0] < 0 or nb[0] >= grid_w or nb[1] < 0 or nb[1] >= grid_h:
                continue
            if nb in walls_set:
                continue

            tentative_g = g_score[current] + 1
            if tentative_g < g_score.get(nb, float('inf')):
                came_from[nb] = current
                g_score[nb] = tentative_g
                f = tentative_g + heuristic(nb, goal)
                heapq.heappush(open_set, (f, nb))

    return []  # Không tìm được đường


# ── Enemy ────────────────────────────────────────────────────────────────────

# Tầm phát hiện người chơi (tính theo ô lưới)
DETECTION_RANGE = 12

class Enemy(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.groups = game.all_sprites, game.enemies
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.game = game
        self.facing = (0, 1)
        if hasattr(game, 'monster_images'):
            self.original_image = game.monster_images.get(self.facing, game.monster_img)
        else:
            self.original_image = game.monster_img
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect()

        self.x = x
        self.y = y
        self.pixel_x = float(x * TILESIZE)
        self.pixel_y = float(y * TILESIZE)
        self.rect.x = self.pixel_x
        self.rect.y = self.pixel_y

        self.vx, self.vy = random.choice([(1, 0), (-1, 0), (0, 1), (0, -1)])

        self.moving = False
        self.speed = 100.0
        self.move_progress = 0.0

        self.hp = 50
        self.max_hp = 50

        self.last_damage_time = 0
        self.last_attack_time = 0

        # A* state
        self.path = []           # Danh sách ô cần đi qua
        self.path_timer = 0      # Bộ đếm để tính lại path theo chu kỳ
        self.PATH_INTERVAL = 45  # Tính lại mỗi 45 frames (~0.75s ở 60fps)

        # Cache walls_set - sẽ build lần đầu khi cần
        self._walls_set = None
        self._grid_w = WIDTH // TILESIZE
        self._grid_h = HEIGHT // TILESIZE

    # ── Helpers ──────────────────────────────────────────────────────────────

    def _get_walls_set(self):
        """Tạo tập hợp tọa độ tường để tra cứu O(1)."""
        if self._walls_set is None:
            self._walls_set = {(w.x, w.y) for w in self.game.walls}
        return self._walls_set

    def _player_tile(self):
        """Tọa độ lưới của người chơi."""
        p = self.game.player
        return (int(p.pixel_x // TILESIZE), int(p.pixel_y // TILESIZE))

    def _my_tile(self):
        return (self.x, self.y)

    def _manhattan_to_player(self):
        px, py = self._player_tile()
        return abs(self.x - px) + abs(self.y - py)

    # ── Tấn công / nhận sát thương ──────────────────────────────────────────

    def take_damage(self, amount):
        self.hp -= amount
        self.last_damage_time = pygame.time.get_ticks()
        if self.hp <= 0:
            if hasattr(self.game, 'monster_death_sound'):
                self.game.monster_death_sound.play()
            self.kill()

    def draw_hp_bar(self, screen):
        bar_w = int(TILESIZE * 1.2)
        bar_h = 6
        fill = (self.hp / self.max_hp) * bar_w
        fill = max(0, fill)
        outline_rect = pygame.Rect(self.rect.centerx - bar_w / 2, self.rect.top - 12, bar_w, bar_h)
        fill_rect = pygame.Rect(self.rect.centerx - bar_w / 2, self.rect.top - 12, fill, bar_h)
        pygame.draw.rect(screen, DARKGREY, outline_rect)
        pygame.draw.rect(screen, RED, fill_rect)
        pygame.draw.rect(screen, WHITE, outline_rect, 1)

    # ── Di chuyển ────────────────────────────────────────────────────────────

    def collide_with_walls(self, dx=0, dy=0):
        new_x = self.x + dx
        new_y = self.y + dy
        if new_x < 0 or new_x >= self._grid_w or new_y < 0 or new_y >= self._grid_h:
            return True
        for wall in self.game.walls:
            if wall.x == new_x and wall.y == new_y:
                return True
        return False

    def move(self, dx, dy):
        """Thực hiện di chuyển sang ô kế tiếp nếu không có tường."""
        if not self.moving:
            if dx != 0 or dy != 0:
                self.facing = (dx, dy)
                if hasattr(self.game, 'monster_images'):
                    self.original_image = self.game.monster_images.get(self.facing, self.game.monster_img)

            if not self.collide_with_walls(dx, dy):
                self.x += dx
                self.y += dy
                self.moving = True
            else:
                # Gặp tường: xóa path, chọn hướng ngẫu nhiên
                self.path = []
                self.vx, self.vy = random.choice([(1, 0), (-1, 0), (0, 1), (0, -1)])

    def _decide_next_step(self):
        """
        Quyết định bước di chuyển tiếp theo:
        - Nếu player trong tầm DETECTION_RANGE → dùng A*
        - Ngược lại → đi ngẫu nhiên
        """
        dist = self._manhattan_to_player()

        if dist <= DETECTION_RANGE:
            # ── Tính lại A* theo chu kỳ ──
            self.path_timer += 1
            if self.path_timer >= self.PATH_INTERVAL or not self.path:
                self.path_timer = 0
                walls = self._get_walls_set()
                self.path = astar(
                    walls,
                    self._grid_w,
                    self._grid_h,
                    self._my_tile(),
                    self._player_tile()
                )

            # ── Bước theo path ──
            if self.path:
                next_tile = self.path[0]
                dx = next_tile[0] - self.x
                dy = next_tile[1] - self.y
                self.path.pop(0)
                self.move(dx, dy)
                return

        # ── Fallback: đi ngẫu nhiên ──
        self.path = []
        self.move(self.vx, self.vy)

    # ── Update loop ──────────────────────────────────────────────────────────

    def update(self):
        target_x = self.x * TILESIZE
        target_y = self.y * TILESIZE

        angle = 0
        if self.pixel_x != target_x or self.pixel_y != target_y:
            self.moving = True
            dx = target_x - self.pixel_x
            dy = target_y - self.pixel_y
            dist = math.hypot(dx, dy)

            cycle = (self.move_progress * math.pi) / (TILESIZE / 2.0)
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

            angle = math.cos(cycle) * 8

            if pygame.time.get_ticks() - self.last_damage_time < 150:
                tint = self.original_image.copy()
                tint.fill((255, 60, 60), special_flags=pygame.BLEND_MULT)
                self.image = pygame.transform.rotate(tint, angle)
            else:
                self.image = pygame.transform.rotate(self.original_image, angle)
        else:
            self.moving = False

            if pygame.time.get_ticks() - self.last_damage_time < 150:
                tint = self.original_image.copy()
                tint.fill((255, 60, 60), special_flags=pygame.BLEND_MULT)
                self.image = pygame.transform.rotate(tint, angle)
            else:
                self.image = pygame.transform.rotate(self.original_image, angle)

            self.move_progress = 0
            self._decide_next_step()   # ← A* thay thế random walk

        self.rect = self.image.get_rect()
        self.rect.center = (self.pixel_x + TILESIZE / 2, self.pixel_y + TILESIZE / 2)
