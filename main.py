import sys
import pygame
import config
import storage
from core import turn
from display.render import RendererGenerik
from display.ui import cek_klik_tombol, gambar_layar_ui

TOMBOL_ARAH = {
    pygame.K_UP: config.ARAH_ATAS,
    pygame.K_w: config.ARAH_ATAS,
    pygame.K_DOWN: config.ARAH_BAWAH,
    pygame.K_s: config.ARAH_BAWAH,
    pygame.K_LEFT: config.ARAH_KIRI,
    pygame.K_a: config.ARAH_KIRI,
    pygame.K_RIGHT: config.ARAH_KANAN,
    pygame.K_d: config.ARAH_KANAN,
}


def mulai_game_baru():
    state = turn.buat_permainan()
    storage.simpan_rekor(state["lantai"])
    return state


def tangani_aksi_menu(aksi, state_layar, game_state):
    if state_layar == config.STATE_MENU:
        if aksi == "mulai":
            return config.STATE_MAIN, mulai_game_baru(), True
        if aksi == "rekor":
            return config.STATE_REKOR, game_state, True
        if aksi == "keluar":
            return state_layar, game_state, False

    elif state_layar == config.STATE_REKOR:
        if aksi == "menu":
            return config.STATE_MENU, game_state, True

    elif state_layar == config.STATE_JEDA:
        if aksi == "lanjut":
            return config.STATE_MAIN, game_state, True
        if aksi == "ulangi":
            turn.ulangi_lantai(game_state)
            return config.STATE_MAIN, game_state, True
        if aksi == "menu":
            return config.STATE_MENU, game_state, True

    elif state_layar == config.STATE_BERHASIL:
        if aksi == "lanjut_lantai":
            turn.lanjut_lantai(game_state)
            storage.simpan_rekor(game_state["lantai"])
            return config.STATE_MAIN, game_state, True
        if aksi == "ulangi":
            turn.ulangi_lantai(game_state)
            return config.STATE_MAIN, game_state, True

    elif state_layar == config.STATE_MENANG:
        if aksi == "main_lagi":
            return config.STATE_MAIN, mulai_game_baru(), True
        if aksi == "menu":
            return config.STATE_MENU, game_state, True

    elif state_layar == config.STATE_GAGAL:
        if aksi == "ulangi":
            turn.ulangi_lantai(game_state)
            return config.STATE_MAIN, game_state, True
        if aksi == "menu":
            return config.STATE_MENU, game_state, True

    return state_layar, game_state, True


def main():
    pygame.init()
    layar = pygame.display.set_mode((config.LEBAR_LAYAR, config.TINGGI_LAYAR))
    pygame.display.set_caption(config.JUDUL_GAME)
    clock = pygame.time.Clock()

    renderer = RendererGenerik()
    state_layar = config.STATE_MENU
    game_state = None
    berjalan = True

    while berjalan:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                berjalan = False

            elif event.type == pygame.KEYDOWN:
                if state_layar == config.STATE_MAIN and game_state is not None:
                    if event.key in (pygame.K_ESCAPE, pygame.K_p):
                        state_layar = config.STATE_JEDA
                    elif event.key == pygame.K_r:
                        turn.ulangi_lantai(game_state)
                    elif event.key in TOMBOL_ARAH:
                        hasil = turn.jalankan_giliran(game_state, TOMBOL_ARAH[event.key])
                        if hasil == config.HASIL_LANTAI_SELESAI:
                            storage.simpan_rekor(game_state["lantai"])
                            state_layar = config.STATE_BERHASIL
                        elif hasil == config.HASIL_MENANG:
                            storage.simpan_rekor(game_state["lantai"])
                            state_layar = config.STATE_MENANG
                        elif hasil == config.HASIL_KALAH:
                            state_layar = config.STATE_GAGAL
                elif state_layar == config.STATE_JEDA and event.key in (pygame.K_ESCAPE, pygame.K_p):
                    state_layar = config.STATE_MAIN
                elif state_layar == config.STATE_REKOR and event.key == pygame.K_ESCAPE:
                    state_layar = config.STATE_MENU

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if state_layar != config.STATE_MAIN:
                    aksi = cek_klik_tombol(state_layar, event.pos)
                    if aksi is not None:
                        state_layar, game_state, berjalan = tangani_aksi_menu(
                            aksi, state_layar, game_state
                        )

        if state_layar == config.STATE_MAIN and game_state is not None:
            renderer.gambar_game(layar, game_state)
        elif state_layar in (config.STATE_MENU, config.STATE_REKOR):
            rekor = storage.muat_rekor() if state_layar == config.STATE_REKOR else None
            gambar_layar_ui(layar, state_layar, rekor_terbaik=rekor, overlay=False)
        else:
            if game_state is not None:
                renderer.gambar_game(layar, game_state)
            gambar_layar_ui(layar, state_layar, overlay=True)

        pygame.display.flip()
        clock.tick(config.FPS)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()