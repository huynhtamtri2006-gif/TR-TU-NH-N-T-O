import pygame
import os

pygame.init()
pygame.display.set_mode((1,1))

folder = "assets"
files = [
    'Screenshot 2026-03-22 130548.png', 
    'Screenshot 2026-03-22 130600.png', 
    'Screenshot 2026-03-22 130620.png', 
    'Screenshot 2026-03-22 130628.png'
]

def keep_character_only(img):
    w, h = img.get_size()
    
    # Pre-emptively clear the bottom edge (often a phone UI home bar or scrollbar)
    # 20 pixels from bottom
    for x in range(w):
        for y in range(h-20, h):
            img.set_at((x, y), (0, 0, 0, 0))
            
    # Also aggressively flood fill from bottom center just in case
    def flood(start):
        stack = [start]
        visited = set()
        while stack:
            px, py = stack.pop()
            if (px, py) in visited: continue
            visited.add((px, py))
            c = img.get_at((px, py))
            if c.a > 0 and (c.r > 100 or c.g > 100 or c.b > 100):
                img.set_at((px, py), (0,0,0,0))
                if px > 0: stack.append((px-1, py))
                if px < w-1: stack.append((px+1, py))
                if py > 0: stack.append((px, py-1))
                if py < h-1: stack.append((px, py+1))
                
    flood((w//2, h-1))

    # Isolated Component Filter to keep only the character
    start_pos = None
    for r in range(0, min(w, h)//2, 5):
        for angle in [0, 90, 180, 270]:
            if angle == 0: x, y = w//2, h//2 - r
            elif angle == 180: x, y = w//2, h//2 + r
            elif angle == 90: x, y = w//2 + r, h//2
            else: x, y = w//2 - r, h//2
            
            if 0 <= x < w and 0 <= y < h:
                if img.get_at((x, y)).a > 50:
                    start_pos = (x, y)
                    break
        if start_pos: break
        
    if not start_pos: return
        
    stack = [start_pos]
    visited = set()
    
    while stack:
        x, y = stack.pop()
        if (x, y) in visited: continue
        visited.add((x, y))
        
        if x > 0 and img.get_at((x-1, y)).a > 0: stack.append((x-1, y))
        if x < w - 1 and img.get_at((x+1, y)).a > 0: stack.append((x+1, y))
        if y > 0 and img.get_at((x, y-1)).a > 0: stack.append((x, y-1))
        if y < h - 1 and img.get_at((x, y+1)).a > 0: stack.append((x, y+1))
        
    # Set everything else to transparent
    cleared = 0
    for x in range(w):
        for y in range(h):
            if (x, y) not in visited:
                if img.get_at((x,y)).a > 0:
                    img.set_at((x, y), (0, 0, 0, 0))
                    cleared += 1
    print(f"Cleared {cleared} disconnected pixels.")

for f in files:
    path = os.path.join(folder, f)
    if os.path.exists(path):
        img = pygame.image.load(path).convert_alpha()
        keep_character_only(img)
        pygame.image.save(img, path)
        print(f"Isolated character for {f}")
