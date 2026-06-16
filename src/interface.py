import pygame
import sys

def draw_bar(screen, label, value, x, y):
    pygame.draw.rect(screen, (80, 80, 80), (x, y, 200, 20))
    pygame.draw.rect(screen, (80, 180, 120), (x, y, value * 2, 20))
    text = font.render(f"{label}: {value}", True, (255, 255, 255))
    screen.blit(text, (x, y - 22))

def draw_button(screen, text, rect):
    pygame.draw.rect(screen, (60, 60, 80), rect)
    label = font.render(text, True, (255, 255, 255))
    screen.blit(label, (rect.x + 10, rect.y + 10))

def draw_text(screen, text, x, y, font_obj, color=(255, 255, 255)):
    rendered = font_obj.render(text, True, color)
    screen.blit(rendered, (x, y))

def draw_wrapped_text(screen, text, x, y, font, max_width, color=(255,255,255)):
    words = text.split()
    lines = []
    current_line = ""

    for word in words:
        test_line = current_line + word + " "

        if font.size(test_line)[0] <= max_width:
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = word + " "

    lines.append(current_line)

    for i, line in enumerate(lines):
        rendered = font.render(line, True, color)
        screen.blit(rendered, (x, y + i * 30))
