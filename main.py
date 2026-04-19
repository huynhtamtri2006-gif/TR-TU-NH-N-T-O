import pygame
import sys
import math
import heapq
import os
from settings import *
from player import Player
from level import Wall, House, LEVEL_MAP, ExpBottle, HpBottle
from enemy import Enemy

class Game:
    def __init__(self):
        # Thiết lập Buffer âm thanh nhỏ (512) để tránh độ trễ (latency) mặc định của Pygame (4096)
        pygame.mixer.pre_init(44100, -16, 2, 512)
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Tìm Đường Về Nhà")
        self.clock = pygame.time.Clock()
        self.running = True
        self.state = "menu"
        self.game_mode = "player"  # Chế độ mặc định: người chơi
        pygame.font.init()
        self.load_data()

    def load_data(self):
        game_folder = os.path.dirname(__file__)
        img_folder = os.path.join(game_folder, 'assets')
        
        # Load Menu Background
        try:
            # Thử load Nen.png trước, rồi fallback sang Nen.jpg
            for bg_name in ('Nen.png', 'Nen.jpg'):
                try:
                    self.menu_bg_img = pygame.image.load(os.path.join(img_folder, bg_name)).convert()
                    self.menu_bg_img = pygame.transform.scale(self.menu_bg_img, (WIDTH, HEIGHT))
                    # Che ký hiệu ngôi sao ở góc dưới phải của ảnh nền
                    patch_color = self.menu_bg_img.get_at((WIDTH - 5, HEIGHT - 5))[:3]
                    pygame.draw.rect(self.menu_bg_img, patch_color, (WIDTH - 80, HEIGHT - 80, 80, 80))
                    break
                except:
                    pass
            else:
                self.menu_bg_img = pygame.Surface((WIDTH, HEIGHT))
                self.menu_bg_img.fill(DARKGREY)
        except:
            self.menu_bg_img = pygame.Surface((WIDTH, HEIGHT))
            self.menu_bg_img.fill(DARKGREY)
            
        def clean_sprite(filename):
            img = pygame.image.load(os.path.join(img_folder, filename)).convert_alpha()
            w, h = img.get_size()
            
            # Cắt lề cực mạnh (Bottom 22%, Sides 16%) để xóa hẳn dải mảng xám của thanh UI/Bóng
            crop_top = int(h * 0.05)
            crop_bottom = int(h * 0.22)
            crop_side = int(w * 0.16)
            
            new_w = max(1, w - 2 * crop_side)
            new_h = max(1, h - crop_top - crop_bottom)
            
            clean_img = pygame.Surface((new_w, new_h), pygame.SRCALPHA)
            clean_img.blit(img, (0, 0), pygame.Rect(crop_side, crop_top, new_w, new_h))
            
            pixels = pygame.PixelArray(clean_img)
            for x in range(new_w):
                for y in range(new_h):
                    c = clean_img.unmap_rgb(pixels[x][y])
                    if c.r > 245 and c.g > 245 and c.b > 245:
                        pixels[x][y] = (0, 0, 0, 0)
            pixels.close()
            
            return pygame.transform.scale(clean_img, (TILESIZE, TILESIZE))
        
        try:
            self.hero_images = {
                (0, 1): clean_sprite('Screenshot 2026-03-22 130548.png'),
                (1, 0): clean_sprite('Screenshot 2026-03-22 130600.png'),
                (-1, 0): clean_sprite('Screenshot 2026-03-22 130620.png'),
                (0, -1): clean_sprite('Screenshot 2026-03-22 130628.png'),
            }
            self.hero_img = self.hero_images[(0, 1)]
        except Exception as e:
            print("Error loading hero directional sprites:", e)
            try:
                self.hero_img = pygame.image.load(os.path.join(img_folder, 'hero.png')).convert_alpha()
                self.hero_img = pygame.transform.scale(self.hero_img, (TILESIZE, TILESIZE))
            except:
                self.hero_img = pygame.Surface((TILESIZE, TILESIZE))
            self.hero_images = {k: self.hero_img for k in [(0, 1), (1, 0), (-1, 0), (0, -1)]}
            
        try:
            self.monster_images = {
                (0, 1): clean_sprite('Screenshot 2026-03-22 155828.png'),
                (1, 0): clean_sprite('Screenshot 2026-03-22 155853.png'),
                (-1, 0): clean_sprite('Screenshot 2026-03-22 155912.png'),
                (0, -1): clean_sprite('Screenshot 2026-03-22 155919.png'),
            }
            self.monster_img = self.monster_images[(0, 1)]
        except Exception as e:
            print("Error loading monster directional sprites:", e)
            try:
                self.monster_img = pygame.image.load(os.path.join(img_folder, 'monster.png')).convert_alpha()
                self.monster_img = pygame.transform.scale(self.monster_img, (TILESIZE, TILESIZE))
            except:
                self.monster_img = pygame.Surface((TILESIZE, TILESIZE))
            self.monster_images = {k: self.monster_img for k in [(0, 1), (1, 0), (-1, 0), (0, -1)]}
            
        try:
            self.wall_img = pygame.image.load(os.path.join(img_folder, 'wall.png')).convert_alpha()
            self.wall_img = pygame.transform.scale(self.wall_img, (TILESIZE, TILESIZE))
        except:
            self.wall_img = pygame.Surface((TILESIZE, TILESIZE))
            
        try:
            self.treasure_img = pygame.image.load(os.path.join(img_folder, 'treasure.png')).convert_alpha()
            self.treasure_img = pygame.transform.scale(self.treasure_img, (TILESIZE, TILESIZE))
        except:
            self.treasure_img = pygame.Surface((TILESIZE, TILESIZE))
            self.treasure_img.fill(GREEN)
            
        try:
            self.hp_potion_img = pygame.image.load(os.path.join(img_folder, 'potion_red.png')).convert_alpha()
            self.hp_potion_img = pygame.transform.scale(self.hp_potion_img, (int(TILESIZE*0.7), int(TILESIZE*0.7)))
        except:
            self.hp_potion_img = pygame.Surface((int(TILESIZE*0.7), int(TILESIZE*0.7)))
            self.hp_potion_img.fill(RED)
            
        try:
            self.exp_potion_img = pygame.image.load(os.path.join(img_folder, 'potion_yellow.png')).convert_alpha()
            self.exp_potion_img = pygame.transform.scale(self.exp_potion_img, (int(TILESIZE*0.7), int(TILESIZE*0.7)))
        except:
            self.exp_potion_img = pygame.Surface((int(TILESIZE*0.7), int(TILESIZE*0.7)))
            self.exp_potion_img.fill(YELLOW)
            
        try:
            self.vetchem_img = pygame.image.load(os.path.join(img_folder, 'vetchem.png')).convert()
            self.vetchem_img.set_colorkey((0, 0, 0))
            self.vetchem_img = pygame.transform.scale(self.vetchem_img, (int(TILESIZE * 1.5), int(TILESIZE * 1.5)))
        except:
            self.vetchem_img = pygame.Surface((int(TILESIZE * 1.5), int(TILESIZE * 1.5)), pygame.SRCALPHA)
            
        try:
            raw_slash = pygame.image.load(os.path.join(img_folder, 'vetchemquaivat.png')).convert_alpha()
            w_s, h_s = raw_slash.get_size()
            
            clean_slash = pygame.Surface((w_s, h_s), pygame.SRCALPHA)
            clean_slash.blit(raw_slash, (0, 0))
            
            bg_color = raw_slash.get_at((0, 0))
            
            pixels = pygame.PixelArray(clean_slash)
            
            # Thuật toán Loang (DFS Flood Fill) bắt đầu từ 4 góc ảnh
            # Đảm bảo CHỈ xóa phần nền chạm vào viền ngoài, 
            # tuyệt đối không ăn lẹm vào phần lõi sáng bên trong thanh kiếm.
            visited = set()
            stack = [(0, 0), (w_s-1, 0), (0, h_s-1), (w_s-1, h_s-1)]
            
            # Thu hẹp dung sai để thuật toán loang dừng lại ngay khi chạm vào bất kỳ viền/bóng nào của thân kiếm.
            MAX_TOLERANCE = 90
            
            while stack:
                x, y = stack.pop()
                if (x, y) in visited:
                    continue
                visited.add((x, y))
                
                c = clean_slash.unmap_rgb(pixels[x][y])
                dist = abs(c.r - bg_color.r) + abs(c.g - bg_color.g) + abs(c.b - bg_color.b)
                
                if dist < MAX_TOLERANCE:
                    # Xóa dứt khoát vùng nền ngoài cùng thành 100% trong suốt
                    pixels[x][y] = (0, 0, 0, 0)
                    
                    # Loang tiếp ra 4 hướng xung quanh
                    for nx, ny in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
                        if 0 <= nx < w_s and 0 <= ny < h_s:
                            if (nx, ny) not in visited:
                                stack.append((nx, ny))
                                
            pixels.close()
            self.monster_slash_img = pygame.transform.scale(clean_slash, (int(TILESIZE * 1.5), int(TILESIZE * 1.5)))
        except Exception as e:
            print("Failed to load monster slash:", e)
            self.monster_slash_img = pygame.Surface((int(TILESIZE * 1.5), int(TILESIZE * 1.5)), pygame.SRCALPHA)

        # Load Audio
        try:
            self.slash_sound = pygame.mixer.Sound(os.path.join(img_folder, 'Am_thanh_tieng_guom_dam-www_tiengdong_com.mp3'))
            self.slash_sound.set_volume(0.8) # Chỉnh volume vừa phải
            
            self.monster_slash_sound = pygame.mixer.Sound(os.path.join(img_folder, 'tieng_riu_chem_vao_ke_thu_ke_dich-www_tiengdong_com.mp3'))
            self.monster_slash_sound.set_volume(0.6) # Âm thanh quái nhỏ hơn chút để không ồn
            
            snd = pygame.mixer.Sound(os.path.join(img_folder, 'tieng_co_the_bi_chem_vo_tung_toe_chay_mau-www_tiengdong_com.mp3'))
            
            # Cắt bỏ khoảng lặng (silence) cực kỳ thường gặp ở đầu các file âm thanh tải trên mạng
            try:
                raw_bytes = snd.get_raw()
                import struct
                # 16-bit signed stereo = 2 bytes/sample. 
                samples = struct.unpack(f"<{len(raw_bytes)//2}h", raw_bytes)
                first_idx = 0
                for i, s in enumerate(samples):
                    if abs(s) > 300: # Ngưỡng âm lượng để xác định file thực sự bắt đầu kêu
                        first_idx = i
                        break
                if first_idx > 0:
                    first_idx = first_idx - (first_idx % 2) # Căn chỉnh frame âm thanh stereo
                    trimmed = struct.pack(f"<{len(samples)-first_idx}h", *samples[first_idx:])
                    snd = pygame.mixer.Sound(buffer=trimmed)
            except Exception as e_trim:
                print("Could not trim audio:", e_trim)
                
            self.monster_death_sound = snd
            self.monster_death_sound.set_volume(0.7) # m lượng hợp lý khi bị tiêu diệt
        except Exception as e:
            print("Failed to load audio:", e)

    def new(self):
        self.all_sprites = pygame.sprite.Group()
        self.walls = pygame.sprite.Group()
        self.houses = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.exp_bottles = pygame.sprite.Group()
        self.hp_bottles = pygame.sprite.Group()
        
        # Load map
        for row, tiles in enumerate(LEVEL_MAP):
            for col, tile in enumerate(tiles):
                if tile == '1':
                    Wall(self, col, row)
                elif tile == 'P':
                    self.player = Player(self, col, row)
                elif tile == 'H':
                    House(self, col, row)
                elif tile == 'E':
                    Enemy(self, col, row)
                elif tile == 'X':
                    ExpBottle(self, col, row)
                elif tile == 'M':
                    HpBottle(self, col, row)
        
        self.start_time = pygame.time.get_ticks()
        self.total_paused_time = 0
        self.player_last_damage_time = 0
        
        # Trạng thái AI A*
        self.ai_path = []          # Danh sách tile sẽ đi (tọa độ tile)
        self.ai_last_tile = None   # Tile cuối cùng AI đã đứng (để detect khi sang tile mới)
        self.ai_attack_timer = 0   # Cooldown tấn công quái gần đó
        
        # Trạng thái Hill Climbing
        self.hc_stuck = False      # True khi bị kẹt local optimum
        
        # Phát nhạc nền kịch tính khi vào game
        try:
            game_folder = os.path.dirname(__file__)
            music_path = os.path.join(game_folder, 'assets', 'nhac_kich_tinh_don_dap-www_tiengdong_com.mp3')
            pygame.mixer.music.load(music_path)
            pygame.mixer.music.set_volume(0.5)  # Âm lượng vừa phải để không lấn át hiệu ứng
            pygame.mixer.music.play(-1)  # Phát lặp vô hạn
        except Exception as e:
            print("Failed to play gameplay music:", e)
        
        self.run()

    def run(self):
        self.playing = True
        self.state = "playing"
        while self.playing:
            self.dt = self.clock.tick(FPS) / 1000.0
            self.events()
            if self.playing: 
                self.update()
                self.draw()
            
        if self.state != "playing" and self.state != "restart" and self.state != "menu":
            self.show_end_screen()

    def quit(self):
        pygame.quit()
        sys.exit()

    # ──────────────────────────── A* PATHFINDING ────────────────────────────
    def astar(self, start, goal):
        """Tính đường ngắn nhất từ (sx,sy) đến (gx,gy) trên lưới tile.
        Trả về list các bước (x,y), không bao gồm điểm xuất phát.
        """
        wall_set = {(w.x, w.y) for w in self.walls}
        
        def h(a, b):
            return abs(a[0]-b[0]) + abs(a[1]-b[1])  # Manhattan
        
        open_heap = []
        heapq.heappush(open_heap, (h(start, goal), 0, start))
        came_from = {start: None}
        g_score = {start: 0}
        
        while open_heap:
            _, g, current = heapq.heappop(open_heap)
            
            if current == goal:
                # Truy vết đường đi
                path = []
                node = current
                while came_from[node] is not None:
                    path.append(node)
                    node = came_from[node]
                path.reverse()
                return path
            
            for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
                nb = (current[0]+dx, current[1]+dy)
                if nb in wall_set:
                    continue
                # Kiểm tra biên bản đồ
                if nb[0] < 0 or nb[0] >= WIDTH//TILESIZE or nb[1] < 0 or nb[1] >= HEIGHT//TILESIZE:
                    continue
                tentative_g = g + 1
                if tentative_g < g_score.get(nb, float('inf')):
                    g_score[nb] = tentative_g
                    f = tentative_g + h(nb, goal)
                    heapq.heappush(open_heap, (f, tentative_g, nb))
                    came_from[nb] = current
        return []  # Không tìm thấy đường

    # ──────────────────────────── AI CONTROLLER ────────────────────────────
    def ai_step(self):
        """Gọi mỗi frame khi game_mode=='ai'. Điều khiển player theo A*."""
        p = self.player
        now = pygame.time.get_ticks()
        
        # 1. Tấn công quái gần (nếu trong tầm 1.2 tile)
        for enemy in self.enemies:
            dist = math.hypot(p.pixel_x - enemy.pixel_x, p.pixel_y - enemy.pixel_y)
            if dist < TILESIZE * 1.4:
                if now - self.ai_attack_timer > 300:
                    self.ai_attack_timer = now
                    p.attack()
                return  # Ưu tiên chiến đấu trước, đứng yên tính đường sau
        
        # 2. Tìm mục tiêu (kho báu / ngôi nhà)
        if not self.houses:
            return
        target_house = next(iter(self.houses))
        goal = (target_house.x, target_house.y)
        start = (p.x, p.y)
        
        # 3. Tính lại path khi sang tile mới hoặc path rỗng
        current_tile = (p.x, p.y)
        if current_tile != self.ai_last_tile or not self.ai_path:
            self.ai_last_tile = current_tile
            self.ai_path = self.astar(start, goal)
        
        # 4. Thực hiện bước tiếp theo
        if self.ai_path and not p.moving:
            next_tile = self.ai_path[0]
            dx = next_tile[0] - p.x
            dy = next_tile[1] - p.y
            p.move(dx=dx, dy=dy)
            if (p.x, p.y) == next_tile:
                self.ai_path.pop(0)  # Đã đến tile—loại bỏ khỏi path

    # ──────────────────────── HILL CLIMBING CONTROLLER ────────────────────────
    def hill_climbing_step(self):
        """Greedy: mỗi bước chọn hàng xóm gần đích nhất.
        Bị kẹt nếu không có hàng xóm nào gần hơn hiện tại (local optimum).
        """
        p = self.player
        now = pygame.time.get_ticks()
        
        # Tấn công quái gần
        for enemy in self.enemies:
            dist = math.hypot(p.pixel_x - enemy.pixel_x, p.pixel_y - enemy.pixel_y)
            if dist < TILESIZE * 1.4:
                if now - self.ai_attack_timer > 300:
                    self.ai_attack_timer = now
                    p.attack()
                return
        
        if not self.houses or p.moving:
            return
        
        target_house = next(iter(self.houses))
        goal = (target_house.x, target_house.y)
        current = (p.x, p.y)
        
        wall_set = {(w.x, w.y) for w in self.walls}
        
        def manhattan(a, b):
            return abs(a[0]-b[0]) + abs(a[1]-b[1])
        
        current_dist = manhattan(current, goal)
        
        # Xét 4 hàng xóm, chọn cái gần đích nhất
        best_nb = None
        best_dist = current_dist  # chỉ chấp nhận nếu tốt hơn hiện tại
        
        for dx, dy in ((0,-1),(0,1),(-1,0),(1,0)):
            nb = (current[0]+dx, current[1]+dy)
            if nb in wall_set:
                continue
            if nb[0] < 0 or nb[0] >= WIDTH//TILESIZE or nb[1] < 0 or nb[1] >= HEIGHT//TILESIZE:
                continue
            d = manhattan(nb, goal)
            if d < best_dist:
                best_dist = d
                best_nb = nb
        
        if best_nb is None:
            # Bị kẹt! Không có bước nào cải thiện
            self.hc_stuck = True
        else:
            self.hc_stuck = False
            dx = best_nb[0] - p.x
            dy = best_nb[1] - p.y
            p.move(dx=dx, dy=dy)

    def update(self):
        # Điều khiển AI trước khi sprite update (để move được xử lý ngay)
        if self.game_mode == "ai":
            self.ai_step()
        elif self.game_mode == "hill_climbing":
            self.hill_climbing_step()
        
        self.all_sprites.update()
        
        # Win Condition
        for house in self.houses:
            if math.hypot(self.player.pixel_x - house.x*TILESIZE, self.player.pixel_y - house.y*TILESIZE) < TILESIZE:
                self.state = "win"
                self.playing = False
                pygame.mixer.music.fadeout(1500)  # Phai nhạc khi thắng
                
        now = pygame.time.get_ticks()
        # Va chạm Quái gây sát thương
        for enemy in self.enemies:
            dist = math.hypot(self.player.pixel_x - enemy.pixel_x, self.player.pixel_y - enemy.pixel_y)
            if dist < TILESIZE * 0.8:
                if now - getattr(enemy, 'last_attack_time', 0) > 1000:
                    enemy.last_attack_time = now
                    
                    # Phát âm thanh quái vật chém rừu
                    if hasattr(self, 'monster_slash_sound'):
                        self.monster_slash_sound.play()
                        
                    if now - self.player_last_damage_time > 1000:
                        self.player.hp -= 20
                        self.player_last_damage_time = now
                        if self.player.hp <= 0:
                            self.state = "lose"
                            self.playing = False
                            pygame.mixer.music.fadeout(1500)  # Phai nhạc khi thua
        
        # Nhặt EXP (Tăng ATK, Lên Cấp)
        hits_exp = pygame.sprite.spritecollide(self.player, self.exp_bottles, True)
        if hits_exp:
            self.player.gain_exp(50 * len(hits_exp))
            
        # Nhặt Bình Máu (Hồi HP)
        hits_hp = pygame.sprite.spritecollide(self.player, self.hp_bottles, True)
        if hits_hp:
            # Hồi 40 máu mỗi bình
            self.player.hp = min(self.player.max_hp, self.player.hp + 40 * len(hits_hp))

    def draw_text(self, text, size, color, x, y, animate=False, font_path=None):
        # Cache font để tránh load lại mỗi frame
        if not hasattr(self, '_font_cache'):
            self._font_cache = {}
        cache_key = (font_path, size)
        if cache_key not in self._font_cache:
            if font_path:
                try:
                    self._font_cache[cache_key] = pygame.font.Font(font_path, size)
                except:
                    self._font_cache[cache_key] = pygame.font.SysFont("tahoma,segoeui,arial", size, bold=True)
            else:
                self._font_cache[cache_key] = pygame.font.SysFont("tahoma,segoeui,arial", size, bold=True)
        font = self._font_cache[cache_key]
        text_surface = font.render(text, True, color)
        text_rect = text_surface.get_rect()
        
        offset_y = 0
        if animate:
            offset_y = math.sin(pygame.time.get_ticks() * 0.005) * 6
            
        text_rect.midtop = (x, y + offset_y)
        self.screen.blit(text_surface, text_rect)

    def draw_panel(self, x, y, w, h, bg_color):
        rect = pygame.Rect(x, y, w, h)
        pygame.draw.rect(self.screen, bg_color, rect, border_radius=8)
        pygame.draw.rect(self.screen, WHITE, rect, 2, border_radius=8)

    def draw_hud(self):
        hud_height = 40
        hud_rect = pygame.Rect(0, 0, WIDTH, hud_height)
        
        pygame.draw.rect(self.screen, (20, 20, 20), hud_rect)
        pygame.draw.line(self.screen, WHITE, (0, hud_height), (WIDTH, hud_height), 2)
        
        elapsed_time = (pygame.time.get_ticks() - self.start_time - self.total_paused_time) // 1000
        self.draw_text(f"THỜI GIAN: {elapsed_time}s", 20, YELLOW, 100, 10)
        self.draw_text("MỤC TIÊU: VỀ NHÀ XANH", 20, GREEN, WIDTH / 2, 10, animate=True)
        
        base_pause_rect = pygame.Rect(WIDTH - 120, 5, 110, 30)
        mouse = pygame.mouse.get_pos()
        is_hover = base_pause_rect.collidepoint(mouse)
        offset_y = -3 if is_hover else 0
        
        shadow_rect = pygame.Rect(WIDTH - 120, 8, 110, 30)
        pygame.draw.rect(self.screen, BLACK, shadow_rect, border_radius=5)
        
        pause_rect = pygame.Rect(WIDTH - 120, 5 + offset_y, 110, 30)
        if is_hover:
            pygame.draw.rect(self.screen, WHITE, pause_rect, border_radius=5)
        else:
            pygame.draw.rect(self.screen, LIGHTGREY, pause_rect, border_radius=5)
            
        pygame.draw.rect(self.screen, DARKGREY, pause_rect, 2, border_radius=5)
        self.draw_text("Tạm Dừng", 18, BLACK, WIDTH - 65, 8 + offset_y)
        
        # Ve thanh HUD Stats ben duoi
        pygame.draw.rect(self.screen, DARKGREY, (10, 50, 180, 16), border_radius=4)
        hp_pct = max(0, self.player.hp / self.player.max_hp)
        pygame.draw.rect(self.screen, RED, (10, 50, 180 * hp_pct, 16), border_radius=4)
        pygame.draw.rect(self.screen, WHITE, (10, 50, 180, 16), 1, border_radius=4)
        self.draw_text(f"HP: {self.player.hp}/{self.player.max_hp}", 14, WHITE, 100, 48)
        
        pygame.draw.rect(self.screen, DARKGREY, (10, 72, 180, 16), border_radius=4)
        exp_pct = max(0, self.player.exp / self.player.max_exp)
        pygame.draw.rect(self.screen, YELLOW, (10, 72, 180 * exp_pct, 16), border_radius=4)
        pygame.draw.rect(self.screen, WHITE, (10, 72, 180, 16), 1, border_radius=4)
        self.draw_text(f"Lv.{self.player.level} EXP (ATK+): {self.player.exp}/{self.player.max_exp}", 14, BLACK, 100, 70)
        
        self.draw_text(f"SÁT THƯƠNG: {self.player.atk}", 16, YELLOW, 93, 93)
        
        # Hiển thị thông báo khi AI Hill Climbing bị kẹt
        if self.game_mode == "hill_climbing" and getattr(self, 'hc_stuck', False):
            self.draw_text("AI BỊ KẸT! (Local Optimum)", 24, RED, WIDTH / 2, 50, animate=True)

    def draw(self):
        self.screen.fill(BGCOLOR)
        # self.draw_grid()
        self.all_sprites.draw(self.screen)
        
        for enemy in self.enemies:
            enemy.draw_hp_bar(self.screen)
            
        # Vẽ hiệu ứng chém (vetchem.png)
        if pygame.time.get_ticks() - self.player.last_attack_time < 150:
            angle = 0
            if self.player.facing == (1, 0): angle = 0
            elif self.player.facing == (-1, 0): angle = 180
            elif self.player.facing == (0, -1): angle = 90
            elif self.player.facing == (0, 1): angle = -90
            
            slash_img = pygame.transform.rotate(self.vetchem_img, angle)
            slash_rect = slash_img.get_rect(center=self.player.rect.center)
            
            slash_rect.centerx += int(self.player.facing[0] * TILESIZE * 0.8)
            slash_rect.centery += int(self.player.facing[1] * TILESIZE * 0.8)
            
            self.screen.blit(slash_img, slash_rect, special_flags=pygame.BLEND_RGB_ADD)

        # Vẽ hiệu ứng chém của quái vật
        for enemy in self.enemies:
            if hasattr(enemy, 'last_attack_time') and pygame.time.get_ticks() - enemy.last_attack_time < 150:
                if hasattr(self, 'monster_slash_img'):
                    angle = 0
                    if enemy.facing == (1, 0): angle = 0
                    elif enemy.facing == (-1, 0): angle = 180
                    elif enemy.facing == (0, -1): angle = 90
                    elif enemy.facing == (0, 1): angle = -90
                    
                    m_slash = pygame.transform.rotate(self.monster_slash_img, angle)
                    m_rect = m_slash.get_rect(center=enemy.rect.center)
                    
                    m_rect.centerx += int(enemy.facing[0] * TILESIZE * 0.8)
                    m_rect.centery += int(enemy.facing[1] * TILESIZE * 0.8)
                    self.screen.blit(m_slash, m_rect)
            
        self.draw_hud()
        pygame.display.flip()

    def confirm_exit(self, message="Bạn có chắc chắn muốn thoát game không?"):
        # Chụp lại màn hình hiện tại
        screen_copy = self.screen.copy()
        
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.fill(BLACK)
        overlay.set_alpha(200)
        
        # Mở rộng Panel để chữ không bị tràn viền
        panel_w, panel_h = 550, 220
        panel_x = WIDTH/2 - panel_w/2
        panel_y = HEIGHT/2 - panel_h/2
        
        # Chờ chuột được thả ra hoàn toàn để tránh hiện tượng "double click" nhầm nút ở màn hình trước
        while pygame.mouse.get_pressed()[0]:
            pygame.event.pump()
            pygame.time.delay(10)
            
        pygame.time.wait(100) 
        waiting = True
        result = False
        
        while waiting:
            self.clock.tick(FPS)
            
            # Đè overlay lên trên nền game cũ
            self.screen.blit(screen_copy, (0, 0))
            self.screen.blit(overlay, (0, 0))
            
            self.draw_panel(panel_x, panel_y, panel_w, panel_h, (50, 30, 30))
            
            self.draw_text("XÁC NHẬN THOÁT", 36, YELLOW, WIDTH/2, panel_y + 20, animate=True)
            self.draw_text(message, 22, WHITE, WIDTH/2, panel_y + 80)
            
            btn_w, btn_h = 130, 45
            
            # Căn chỉnh lại khoảng cách 2 nút cho cân xứng
            if self.draw_button("Đồng ý", panel_x + 100, panel_y + 140, btn_w, btn_h, DARKGREY, RED):
                result = True
                waiting = False
                
            if self.draw_button("Hủy bỏ", panel_x + 320, panel_y + 140, btn_w, btn_h, DARKGREY, GREEN):
                result = False
                waiting = False
                pygame.time.wait(150) 
                
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    result = True
                    waiting = False
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    result = False
                    waiting = False
                    
            pygame.display.flip()
            
        return result

    def events(self):
        mouse = pygame.mouse.get_pos()
        pause_rect = pygame.Rect(WIDTH - 120, 5, 110, 30)
        
        for event in pygame.event.get():
            # Yêu cầu xác nhận trước khi đóng băng x cửa sổ
            if event.type == pygame.QUIT:
                if self.confirm_exit():
                    self.quit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1 and pause_rect.collidepoint(mouse):
                    self.show_pause_screen()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.show_pause_screen()
                elif event.key == pygame.K_j or event.key == pygame.K_SPACE:
                    self.player.attack()

    def draw_button(self, text, start_x, start_y, btn_w, btn_h, color_normal, color_hover):
        mouse = pygame.mouse.get_pos()
        click = pygame.mouse.get_pressed()
        
        base_rect = pygame.Rect(start_x, start_y, btn_w, btn_h)
        is_hover = base_rect.collidepoint(mouse)
        offset_y = -4 if is_hover else 0
        
        shadow_rect = pygame.Rect(start_x, start_y + 4, btn_w, btn_h)
        pygame.draw.rect(self.screen, BLACK, shadow_rect, border_radius=10)
        
        rect = pygame.Rect(start_x, start_y + offset_y, btn_w, btn_h)
        clicked = False
        
        if is_hover:
            pygame.draw.rect(self.screen, color_hover, rect, border_radius=10)
            if click[0] == 1:
                clicked = True
        else:
            pygame.draw.rect(self.screen, color_normal, rect, border_radius=10)
            
        pygame.draw.rect(self.screen, WHITE, rect, 2, border_radius=10)
        self.draw_text(text, 24, WHITE, start_x + btn_w / 2, start_y + offset_y + 10)
        
        return clicked

    def _draw_button_visual(self, text, start_x, start_y, btn_w, btn_h, color_normal, color_hover, font_size=24):
        """Chỉ vẽ nút (với hiệu ứng hover), không xử lý click."""
        mouse = pygame.mouse.get_pos()
        base_rect = pygame.Rect(start_x, start_y, btn_w, btn_h)
        is_hover = base_rect.collidepoint(mouse)
        offset_y = -4 if is_hover else 0
        
        shadow_rect = pygame.Rect(start_x, start_y + 4, btn_w, btn_h)
        pygame.draw.rect(self.screen, BLACK, shadow_rect, border_radius=10)
        
        rect = pygame.Rect(start_x, start_y + offset_y, btn_w, btn_h)
        color = color_hover if is_hover else color_normal
        pygame.draw.rect(self.screen, color, rect, border_radius=10)
        pygame.draw.rect(self.screen, WHITE, rect, 2, border_radius=10)
        self.draw_text(text, font_size, WHITE, start_x + btn_w / 2, start_y + offset_y + 10)

    def draw_transparent_button(self, text, rect_x, rect_y, rect_w, rect_h, color_normal, color_hover, font_size=36, font_path=None):
        mouse = pygame.mouse.get_pos()
        click = pygame.mouse.get_pressed()
        rect = pygame.Rect(rect_x, rect_y, rect_w, rect_h)
        is_hover = rect.collidepoint(mouse)
        
        color = color_hover if is_hover else color_normal
        offset_y = -3 if is_hover else 0
        
        # Căn giữa chữ tự động theo chiều cao nút và kích thước font
        text_y = rect_y + (rect_h - font_size) / 2 - 2 + offset_y
        
        # Vẽ bóng (stroke shadow) cho chữ nổi rõ trên hình nền
        self.draw_text(text, font_size, BLACK, rect_x + rect_w/2 + 2, text_y + 2, font_path=font_path)
        self.draw_text(text, font_size, color, rect_x + rect_w/2, text_y, font_path=font_path)
        
        if is_hover and click[0] == 1:
            pygame.time.wait(200) # Đợi nhịp click
            return True
        return False

    def show_pause_screen(self):
        pause_start = pygame.time.get_ticks()
        
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.fill(BLACK)
        overlay.set_alpha(150)
        
        self.screen.blit(overlay, (0, 0))
        
        panel_w, panel_h = 300, 320
        panel_x = WIDTH/2 - panel_w/2
        panel_y = HEIGHT/2 - panel_h/2
        
        self.draw_panel(panel_x, panel_y, panel_w, panel_h, (40, 40, 40))
        pygame.display.flip()
        
        pygame.time.wait(300)
        waiting = True
        while waiting:
            self.clock.tick(FPS)
            
            self.screen.fill(BGCOLOR)
            self.all_sprites.draw(self.screen)
            self.draw_hud()
            
            self.screen.blit(overlay, (0, 0))
            self.draw_panel(panel_x, panel_y, panel_w, panel_h, (40, 40, 40))
            
            self.draw_text("TẠM DỪNG", 40, YELLOW, WIDTH/2, panel_y + 20, animate=True)
            
            btn_w, btn_h = 200, 50
            btn_x = WIDTH/2 - btn_w/2
            
            if self.draw_button("Tiếp Tục", btn_x, panel_y + 90, btn_w, btn_h, DARKGREY, GREEN):
                waiting = False
                
            if self.draw_button("Chơi Lại", btn_x, panel_y + 160, btn_w, btn_h, DARKGREY, YELLOW):
                waiting = False
                self.playing = False
                self.state = "restart"
                
            if self.draw_button("Thoát", btn_x, panel_y + 230, btn_w, btn_h, DARKGREY, RED):
                # Thoát ra bảng Menu ngoài thay vì thoát luôn game
                if self.confirm_exit("Bạn muốn thoát về Màn hình chính?"):
                    self.playing = False
                    self.state = "menu"
                    pygame.mixer.music.stop()  # Dừng nhạc khi về menu
                    waiting = False
                
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    if self.confirm_exit():
                        self.quit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    waiting = False
                    
            pygame.display.flip()
            
        pause_end = pygame.time.get_ticks()
        self.total_paused_time += (pause_end - pause_start)
        pygame.time.wait(200)

    def show_start_screen(self):
        try:
            pygame.mixer.music.load(os.path.join(os.path.dirname(__file__), 'assets', 'nhac_nen_hoi_hop_nghiem_trong-www_tiengdong_com.mp3'))
            pygame.mixer.music.set_volume(0.6)
            pygame.mixer.music.play(-1)
        except Exception as e:
            print("Failed to play menu music:", e)
            
        waiting = True
        pygame.time.wait(300) 
        while waiting:
            self.clock.tick(FPS)
            
            # Vẽ ảnh background Nen.jpg
            self.screen.blit(self.menu_bg_img, (0, 0))
            
            # Tiêu đề game
            self.draw_text("TÌM ĐƯỜNG VỀ NHÀ", 62, (20, 60, 20), WIDTH / 2 + 3, HEIGHT / 4 - 40 + 3, animate=True)
            self.draw_text("TÌM ĐƯỜNG VỀ NHÀ", 62, (144, 238, 144), WIDTH / 2, HEIGHT / 4 - 40, animate=True)
            
            # 2 nút menu khớp với ảnh nền gốc
            btn_w, btn_h = 300, 60
            top_btn_y = HEIGHT/2 - 20
            bot_btn_y = HEIGHT/2 + 65
            
            if self.draw_transparent_button("BẮT ĐẦU", WIDTH/2 - btn_w/2, top_btn_y, btn_w, btn_h, (34, 120, 34), (100, 220, 100), font_size=26):
                self.show_mode_selection()
                pygame.mixer.music.fadeout(500)
                waiting = False
                
            if self.draw_transparent_button("THOÁT GAME", WIDTH/2 - btn_w/2, bot_btn_y, btn_w, btn_h, (34, 120, 34), (100, 220, 100), font_size=26):
                if self.confirm_exit():
                    self.quit()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    if self.confirm_exit():
                        self.quit()
                    
            pygame.display.flip()

    def show_mode_selection(self):
        """Hiển thị bảng lựa chọn chế độ chơi."""
        screen_copy = self.screen.copy()
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.fill(BLACK)
        overlay.set_alpha(180)
        
        panel_w, panel_h = 600, 230
        panel_x = WIDTH / 2 - panel_w / 2
        panel_y = HEIGHT / 2 - panel_h / 2
        
        # Xả hết event cũ, chờ chuột được thả ra mới cho phép click
        pygame.event.clear()
        mouse_ready = False  # Chỉ cho click sau khi chuột đã thả
        
        waiting = True
        while waiting:
            self.clock.tick(FPS)
            self.screen.blit(screen_copy, (0, 0))
            self.screen.blit(overlay, (0, 0))
            self.draw_panel(panel_x, panel_y, panel_w, panel_h, (20, 50, 20))
            
            self.draw_text("CHỌN CHẾ ĐỘ CHƠI", 30, (144, 238, 144), WIDTH / 2, panel_y + 20, animate=True)
            self.draw_text("Bấm vào chế độ để bắt đầu ngay!", 18, (180, 220, 180), WIDTH / 2, panel_y + 65)
            
            btn_w, btn_h = 170, 60
            gap = 20
            btn_y = panel_y + 105
            
            # Tính toán vị trí 3 nút căn giữa
            total_width = (btn_w * 3) + (gap * 2)
            start_x = WIDTH / 2 - total_width / 2
            
            p_btn_x = start_x
            a_btn_x = start_x + btn_w + gap
            h_btn_x = start_x + (btn_w + gap) * 2
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    if self.confirm_exit():
                        self.quit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    waiting = False
                # Chuột đã thả ra → cho phép click từ lần sau
                if event.type == pygame.MOUSEBUTTONUP:
                    mouse_ready = True
                # Chỉ nhận click khi chuột đã được thả ra ít nhất 1 lần
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and mouse_ready:
                    mouse_pos = event.pos
                    p_rect = pygame.Rect(p_btn_x, btn_y, btn_w, btn_h)
                    a_rect = pygame.Rect(a_btn_x, btn_y, btn_w, btn_h)
                    h_rect = pygame.Rect(h_btn_x, btn_y, btn_w, btn_h)
                    
                    if p_rect.collidepoint(mouse_pos):
                        self.game_mode = "player"
                        waiting = False
                    elif a_rect.collidepoint(mouse_pos):
                        self.game_mode = "ai"
                        waiting = False
                    elif h_rect.collidepoint(mouse_pos):
                        self.game_mode = "hill_climbing"
                        waiting = False
            
            # Vẽ nút (chỉ highlight hover, không xử lý click ở đây nữa)
            self._draw_button_visual("NGƯỜI CHƠI", p_btn_x, btn_y, btn_w, btn_h, (34, 100, 34), (100, 240, 100))
            self._draw_button_visual("MÁY CHƠI (A*)", a_btn_x, btn_y, btn_w, btn_h, (34, 80, 120), (80, 160, 240), font_size=20)
            self._draw_button_visual("HILL CLIMBING", h_btn_x, btn_y, btn_w, btn_h, (120, 34, 34), (240, 100, 100), font_size=18)
                    
            pygame.display.flip()


    def show_end_screen(self):
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.fill(BLACK)
        overlay.set_alpha(180)
        self.screen.blit(overlay, (0, 0))
        
        panel_w, panel_h = 400, 300
        panel_x = WIDTH/2 - panel_w/2
        panel_y = HEIGHT/2 - panel_h/2
        elapsed_time = (pygame.time.get_ticks() - self.start_time - self.total_paused_time) // 1000
        
        self.draw_panel(panel_x, panel_y, panel_w, panel_h, (30, 30, 30))
        pygame.display.flip()
        
        pygame.time.wait(300) 
        waiting = True
        while waiting:
            self.clock.tick(FPS)
            
            self.screen.blit(overlay, (0, 0))
            self.draw_panel(panel_x, panel_y, panel_w, panel_h, (30, 30, 30))
            
            if self.state == "win":
                self.draw_text("CHIẾN THẮNG!", 48, GREEN, WIDTH / 2, panel_y + 30, animate=True)
                self.draw_text("Bạn đã tìm được rương kho báu!", 20, WHITE, WIDTH / 2, panel_y + 100)
            elif self.state == "lose":
                self.draw_text("GAME OVER!", 48, RED, WIDTH / 2, panel_y + 30, animate=True)
                self.draw_text("Bạn đã bị quái vật đánh gục!", 20, WHITE, WIDTH / 2, panel_y + 100)
                
            self.draw_text(f"Level chung cuộc: {self.player.level} - Thời gian: {elapsed_time}s", 20, YELLOW, WIDTH / 2, panel_y + 140)

            btn_w, btn_h = 140, 45
            if self.draw_button("Chơi Lại", panel_x + 40, panel_y + 200, btn_w, btn_h, DARKGREY, GREEN):
                waiting = False 
                
            if self.draw_button("Thoát", panel_x + 220, panel_y + 200, btn_w, btn_h, DARKGREY, RED):
                if self.confirm_exit("Thoát về Màn Hình Chính?"):
                    self.state = "menu"
                    waiting = False 

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    if self.confirm_exit():
                        self.quit()
                    
            pygame.display.flip()

if __name__ == "__main__":
    g = Game()
    while g.running:
        if g.state == "menu":
            g.show_start_screen()
        g.new()
