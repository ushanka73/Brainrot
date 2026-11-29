import pygame

def cairo_ke_pygame(surface):
    lebar = surface.get_width()
    tinggi = surface.get_height()
    data = surface.get_data()
    return pygame.image.frombuffer(data, (lebar, tinggi), "BGRA").convert_alpha()