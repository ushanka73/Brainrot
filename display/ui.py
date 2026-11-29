def aksi_menu(pos):
    x, y = pos
    if 420 <= x < 860:
        if 282 <= y < 342:
            return "main"
        if 366 <= y < 426:
            return "top_floor"
        if 450 <= y < 510:
            return "keluar"
    return None


def aksi_jeda(pos):
    x, y = pos
    if 420 <= x < 860:
        if 282 <= y < 342:
            return "lanjutkan"
        if 366 <= y < 426:
            return "ulangi"
        if 450 <= y < 510:
            return "menu"
    return None


def aksi_gagal(pos):
    x, y = pos
    if 416 <= y < 476:
        if 340 <= x < 630:
            return "ulangi"
        if 650 <= x < 940:
            return "menu"
    return None


def aksi_berhasil(pos):
    x, y = pos
    if 416 <= y < 476:
        if 340 <= x < 630:
            return "lantai_berikutnya"
        if 650 <= x < 940:
            return "ulangi"
    return None


def aksi_berhasil_semua(pos):
    x, y = pos
    if 416 <= y < 476:
        if 340 <= x < 630:
            return "main"
        if 650 <= x < 940:
            return "menu"
    return None


def aksi_top_floor(pos):
    x, y = pos
    if 420 <= x < 860 and 450 <= y < 510:
        return "menu"
    return None
