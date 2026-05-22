import pygame
import sys
import os
from pynput import keyboard

# colors
KAT_COLOR = (80, 160, 255)
DON_COLOR = (255, 80, 80)
BG_COLOR = (0, 0, 0)

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

pygame.init()

# window
screen_width, screen_height = 300, 150
pygame.display.set_caption("Phrq's Playstyle Detector")
screen = pygame.display.set_mode((screen_width, screen_height))

# assets
icon_path = resource_path("assets/icon.png")
font_path = resource_path("assets/font.ttf")

if os.path.exists(icon_path):
    pygame.display.set_icon(pygame.image.load(icon_path))

# font
font_size = 64
if os.path.exists(font_path):
    font = pygame.font.Font(font_path, font_size)
else:
    font = pygame.font.SysFont("Arial", font_size, bold=True)

current_style = ""

# ok
VK_A, VK_J = 65, 74
VK_D, VK_L = 68, 76
VK_F13 = 124

def on_press(key):
    global current_style
    try:
        # reset on ESC and F13
        if key == keyboard.Key.esc or key == keyboard.Key.f13:
            current_style = ""
            return

        if hasattr(key, 'vk'):
            if key.vk == VK_A or key.vk == VK_J:
                current_style = "KKDD"
            elif key.vk == VK_D or key.vk == VK_L:
                current_style = "KDDK"
            elif key.vk == VK_F13:
                current_style = ""
    except Exception:
        pass

listener = keyboard.Listener(on_press=on_press)
listener.start()

def draw_styled_text(surface, text, font, center_pos):
    if not text:
        return
    
    surfaces = []
    total_width = 0
    for char in text:
        color = KAT_COLOR if char == 'K' else DON_COLOR
        char_surf = font.render(char, True, color)
        surfaces.append(char_surf)
        total_width += char_surf.get_width()

    curr_x = center_pos[0] - total_width // 2
    y_center = center_pos[1]
    for char_surf in surfaces:
        surface.blit(char_surf, (curr_x, y_center - char_surf.get_height() // 2))
        curr_x += char_surf.get_width()

running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BG_COLOR)
    draw_styled_text(screen, current_style, font, (screen_width // 2, screen_height // 2))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()