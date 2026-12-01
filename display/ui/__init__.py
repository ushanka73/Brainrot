import pygame
import config
from display.pygame_bridge import cairo_ke_pygame
from display.ui.top_floor import gambar_top_floor

_CACHE_MENU = {}
_WARNA_LATAR = (40, 25, 34)


def _ambil_gambar_menu(state_layar):
    if state_layar not in _CACHE_MENU:
        path = config.ASSET_MENU[state_layar]
        _CACHE_MENU[state_layar] = pygame.image.load(path).convert_alpha()
    return _CACHE_MENU[state_layar]


def gambar_layar_ui(layar, state_layar, rekor_terbaik=None, overlay=False):
    if overlay:
        redup = pygame.Surface((config.LEBAR_LAYAR, config.TINGGI_LAYAR), pygame.SRCALPHA)
        redup.fill((20, 12, 18, 150))
        layar.blit(redup, (0, 0))
    else:
        layar.fill(_WARNA_LATAR)

    if state_layar == config.STATE_REKOR:
        surface_cairo = gambar_top_floor(rekor_terbaik)
        layar.blit(cairo_ke_pygame(surface_cairo), (0, 0))
    else:
        layar.blit(_ambil_gambar_menu(state_layar), (0, 0))


def cek_klik_tombol(state_layar, pos_mouse):
    daftar_tombol = config.TOMBOL_MENU.get(state_layar, {})
    for aksi, (x, y, w, h) in daftar_tombol.items():
        if pygame.Rect(x, y, w, h).collidepoint(pos_mouse):
            return aksi
    return None