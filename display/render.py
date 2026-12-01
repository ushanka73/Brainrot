import pygame
import config


class RendererGenerik:
    def __init__(self):
        self._bg_cache = {}
        self._player = pygame.image.load(config.ASSET_PLAYER).convert_alpha()
        self._hytam = pygame.image.load(config.ASSET_HYTAM).convert_alpha()
        self._bayang = pygame.image.load(config.ASSET_BAYANG).convert_alpha()
        self._pintu = pygame.image.load(config.ASSET_PINTU).convert_alpha()
        self._font = pygame.font.SysFont("Liberation Sans", 20, bold=True)

    def _ambil_bg(self, nama_peta):
        if nama_peta not in self._bg_cache:
            path = config.ASSET_LABIRIN[nama_peta]
            self._bg_cache[nama_peta] = pygame.image.load(path).convert()
        return self._bg_cache[nama_peta]

    def _gambar_sel(self, layar, sprite, pos):
        baris, kolom = pos
        x = kolom * config.UKURAN_SEL
        y = baris * config.UKURAN_SEL
        layar.blit(sprite, (x, y))

    def gambar_game(self, layar, state):
        layar.blit(self._ambil_bg(state["nama_peta"]), (0, 0))
        self._gambar_sel(layar, self._pintu, state["pos_exit"])
        self._gambar_sel(layar, self._player, state["pos_dava"])
        self._gambar_sel(layar, self._hytam, state["pos_hytam"])
        if state["bayang_aktif"]:
            self._gambar_sel(layar, self._bayang, state["pos_bayang"])

        teks_hud = (
            f"Lantai {state['lantai']}/{config.TOTAL_LANTAI} ({state['nama_peta']})  |  "
            f"Langkah: {state['langkah_lantai']}  |  ESC: Jeda"
        )
        bayangan = self._font.render(teks_hud, True, (20, 15, 20))
        tulisan = self._font.render(teks_hud, True, (255, 245, 248))
        layar.blit(bayangan, (13, 9))
        layar.blit(tulisan, (12, 8))