import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSET_DIR = os.path.join(BASE_DIR, "asset")
MENU_DIR = os.path.join(ASSET_DIR, "menu")

UKURAN_SEL = 40
BARIS = 18
KOLOM = 32
LEBAR_LAYAR = KOLOM * UKURAN_SEL
TINGGI_LAYAR = BARIS * UKURAN_SEL
FPS = 60
JUDUL_GAME = "Brainrot"

TOTAL_LANTAI = 3
LANTAI_BAYANG_AKTIF = 3

STATE_MENU = "menu"
STATE_MAIN = "main"
STATE_JEDA = "jeda"
STATE_BERHASIL = "berhasil"
STATE_MENANG = "menang"
STATE_GAGAL = "gagal"
STATE_REKOR = "rekor"

HASIL_LANJUT = "lanjut"
HASIL_TERTOLAK = "tertolak"
HASIL_LANTAI_SELESAI = "lantai_selesai"
HASIL_MENANG = "menang"
HASIL_KALAH = "kalah"

ARAH_ATAS = (-1, 0)
ARAH_BAWAH = (1, 0)
ARAH_KIRI = (0, -1)
ARAH_KANAN = (0, 1)

PETA_ARAH = {
    "atas": ARAH_ATAS,
    "bawah": ARAH_BAWAH,
    "kiri": ARAH_KIRI,
    "kanan": ARAH_KANAN,
}

ASSET_LABIRIN = {
    "Otak Kiri": os.path.join(ASSET_DIR, "labirin1.png"),
    "Otak Tengah": os.path.join(ASSET_DIR, "labirin2.png"),
    "Otak Kanan": os.path.join(ASSET_DIR, "labirin3.png"),
}

ASSET_PLAYER = os.path.join(ASSET_DIR, "playersprite.png")
ASSET_HYTAM = os.path.join(ASSET_DIR, "enemy1sprite.png")
ASSET_BAYANG = os.path.join(ASSET_DIR, "enemy2sprite.png")
ASSET_PINTU = os.path.join(ASSET_DIR, "pintu.png")
ASSET_TEMBOK = os.path.join(ASSET_DIR, "tembok.png")

ASSET_MENU = {
    STATE_MENU: os.path.join(MENU_DIR, "menu_utama.png"),
    STATE_JEDA: os.path.join(MENU_DIR, "menu_jeda.png"),
    STATE_BERHASIL: os.path.join(MENU_DIR, "menu_berhasil.png"),
    STATE_MENANG: os.path.join(MENU_DIR, "menu_berhasil_semua.png"),
    STATE_REKOR: os.path.join(MENU_DIR, "menu_top_floor.png"),
    STATE_GAGAL: os.path.join(MENU_DIR, "menu_gagal.png"),
}

TOMBOL_MENU = {
    STATE_MENU: {
        "mulai": (420, 282, 440, 60),
        "rekor": (420, 366, 440, 60),
        "keluar": (420, 450, 440, 60),
    },
    STATE_JEDA: {
        "lanjut": (420, 282, 440, 60),
        "ulangi": (420, 366, 440, 60),
        "menu": (420, 450, 440, 60),
    },
    STATE_BERHASIL: {
        "lanjut_lantai": (340, 416, 290, 60),
        "ulangi": (650, 416, 290, 60),
    },
    STATE_MENANG: {
        "main_lagi": (340, 416, 290, 60),
        "menu": (650, 416, 290, 60),
    },
    STATE_REKOR: {
            "menu": (420, 450, 440, 60),
        },
    STATE_GAGAL: {
        "ulangi": (340, 416, 290, 60),
        "menu": (650, 416, 290, 60),
    },
}

FILE_REKOR = os.path.join(BASE_DIR, "rekor.json")