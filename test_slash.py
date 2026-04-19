import pygame
import os

pygame.init()
screen = pygame.display.set_mode((200, 200))
img_path = 'assets/vetchemquaivat.png'

try:
    img = pygame.image.load(img_path).convert()
    print(f"Loaded successfully. Size {img.get_size()}")
    
    # Analyze colors
    w, h = img.get_size()
    colors = {}
    for x in range(0, w, max(1, w//10)):
        for y in range(0, h, max(1, h//10)):
            c = img.get_at((x,y))[:3]
            colors[c] = colors.get(c, 0) + 1
            
    print("Most common sampled colors:")
    for color, count in sorted(colors.items(), key=lambda i: i[1], reverse=True)[:5]:
        print(f"  {color}: {count}")

except Exception as e:
    print(f"Failed to load: {e}")
