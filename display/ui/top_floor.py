import os
import cairo

GELAP = (0.157, 0.098, 0.133)
TERANG = (1.000, 0.945, 0.961)
LEBAR, TINGGI = 1280, 720
TOMBOL_KEMBALI = (420, 450, 440, 60, "menu_utama")


def teks_tengah(ctx, teks, y):
    ext = ctx.text_extents(teks)
    ctx.move_to((LEBAR - ext.width) / 2 - ext.x_bearing, y)
    ctx.show_text(teks)


def gambar_top_floor(lantai_tertinggi=None):
    if lantai_tertinggi is not None and (
        type(lantai_tertinggi) is not int or lantai_tertinggi < 1
    ):
        raise ValueError("Top Floor harus bilangan bulat positif atau None.")
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, LEBAR, TINGGI)
    ctx = cairo.Context(surface)

    # panel
    ctx.set_source_rgb(*TERANG)
    ctx.rectangle(240, 120, 800, 480)
    ctx.fill_preserve()
    ctx.set_source_rgb(*GELAP)
    ctx.set_line_width(2)
    ctx.stroke()

    # judul + subjudul
    ctx.select_font_face("Liberation Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(42)
    ctx.set_source_rgb(*GELAP)
    teks_tengah(ctx, "TOP FLOOR", 218)

    ctx.select_font_face("Liberation Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(20)
    teks_tengah(ctx, "Lantai tertinggi yang pernah dicapai", 272)

    rekor = "Belum ada rekor" if lantai_tertinggi is None else f"Lantai {lantai_tertinggi}"
    ctx.select_font_face("Liberation Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(48)
    teks_tengah(ctx, rekor, 375)

    # tombol
    x, y, lebar, tinggi, _ = TOMBOL_KEMBALI
    ctx.set_source_rgb(*GELAP)
    ctx.rectangle(x, y, lebar, tinggi)
    ctx.fill()
    ctx.set_source_rgb(*TERANG)
    ctx.set_font_size(21)
    teks_tengah(ctx, "Kembali ke Menu Utama", y + 38)
    return surface


if __name__ == "__main__":
    main_folder = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    asset_folder = os.path.join(main_folder, "asset", "menu")
    os.makedirs(asset_folder, exist_ok=True)
    gambar_top_floor().write_to_png(os.path.join(asset_folder, "menu_top_floor.png"))
