import config
from core.maze import MAZES, acak_lantai, bisa_dilewati, cari_posisi
from core.search import BestFS, target_bayang


def buat_permainan(urutan_peta=None):
    if urutan_peta is None:
        urutan_peta = acak_lantai()

    state = {
        "urutan_peta": list(urutan_peta),
        "lantai": 1,
        "rekor_lantai": 1,
        "total_langkah": 0,
    }
    siapkan_lantai(state)
    return state


def siapkan_lantai(state):
    nama_peta = state["urutan_peta"][state["lantai"] - 1]
    peta = MAZES[nama_peta]
    posisi = cari_posisi(peta)

    state["nama_peta"] = nama_peta
    state["peta"] = peta
    state["pos_dava"] = posisi["D"]
    state["pos_hytam"] = posisi["H"]
    state["pos_bayang"] = posisi["B"]
    state["pos_exit"] = posisi["E"]
    state["arah_terakhir"] = config.ARAH_KANAN
    state["bayang_aktif"] = state["lantai"] >= config.LANTAI_BAYANG_AKTIF
    state["langkah_lantai"] = 0
    state["status"] = config.HASIL_LANJUT


def _gerak_pengejar(peta, pos_lama, target):
    jalur = BestFS(peta, pos_lama, target)
    if len(jalur) > 1:
        return jalur[1]
    return pos_lama


def _kena_tabrakan(dava_baru, dava_lama, musuh_baru, musuh_lama):
    if dava_baru == musuh_baru:
        return True
    if dava_baru == musuh_lama and musuh_baru == dava_lama:
        return True
    return False


def jalankan_giliran(state, arah):
    if state["status"] != config.HASIL_LANJUT:
        return state["status"]

    dr, dc = arah
    dava_lama = state["pos_dava"]
    dava_baru = (dava_lama[0] + dr, dava_lama[1] + dc)

    if not bisa_dilewati(state["peta"], dava_baru[0], dava_baru[1]):
        return config.HASIL_TERTOLAK

    state["pos_dava"] = dava_baru
    state["arah_terakhir"] = arah
    state["langkah_lantai"] += 1
    state["total_langkah"] += 1

    hytam_lama = state["pos_hytam"]
    bayang_lama = state["pos_bayang"]


    if dava_baru == hytam_lama or (state["bayang_aktif"] and dava_baru == bayang_lama):
        state["status"] = config.HASIL_KALAH
        return config.HASIL_KALAH

    if dava_baru == state["pos_exit"]:
        if state["lantai"] >= config.TOTAL_LANTAI:
            state["status"] = config.HASIL_MENANG
        else:
            state["status"] = config.HASIL_LANTAI_SELESAI
        return state["status"]

    hytam_baru = _gerak_pengejar(state["peta"], hytam_lama, dava_baru)
    state["pos_hytam"] = hytam_baru
    if _kena_tabrakan(dava_baru, dava_lama, hytam_baru, hytam_lama):
        state["status"] = config.HASIL_KALAH
        return config.HASIL_KALAH

    if state["bayang_aktif"]:
        target = target_bayang(state["peta"], dava_baru, arah, bayang_lama)
        bayang_baru = _gerak_pengejar(state["peta"], bayang_lama, target)
        state["pos_bayang"] = bayang_baru
        if _kena_tabrakan(dava_baru, dava_lama, bayang_baru, bayang_lama):
            state["status"] = config.HASIL_KALAH
            return config.HASIL_KALAH

    return config.HASIL_LANJUT


def lanjut_lantai(state):
    if state["lantai"] < config.TOTAL_LANTAI:
        state["lantai"] += 1
        state["rekor_lantai"] = max(state["rekor_lantai"], state["lantai"])
        siapkan_lantai(state)


def ulangi_lantai(state):
    siapkan_lantai(state)