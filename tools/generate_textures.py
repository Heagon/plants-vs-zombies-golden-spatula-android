"""Generate all 26 localized UI & battle SFX textures (EN & VI) for PvZ Golden Spatula v1.3.7.

Tracks every texture by exact (assets_file, path_id), preserves exact original dimensions,
uses harmonic/smooth inpainting over stone/wood/book surfaces, and renders crisp outlined
PvZ2_VH_Bold.ttf typography with matching tilt & glow states.
"""
import json
import zipfile
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.ndimage import binary_dilation, distance_transform_edt
import UnityPy

ROOT = Path(r"d:\Torotic\PC\PVZ\pvz-golden-spatula-workspace")
APK = ROOT / "source" / "PvZ-GoldenSpatula-1.3.7-raw.apk"
WORK = ROOT / "work"
ORIG_DIR = WORK / "tex_orig"
EN_DIR = WORK / "tex_en"
VI_DIR = WORK / "tex_vi"
SHEET_DIR = WORK / "sheets"
for d in (ORIG_DIR, EN_DIR, VI_DIR, SHEET_DIR):
    d.mkdir(parents=True, exist_ok=True)

FONT_BOLD = r"D:\Torotic\PC\PVZ\pvz-hybrid-classic-workspace\tools\PvZ2_VH_Bold.ttf"
FONT_SANS = r"D:\Torotic\PC\PVZ\pvz-gacha-android\tools\fonts\NotoSans-Medium.ttf"

TARGETS = [
    ("sharedassets0.assets", 14, "SelectorScreen_Quit1"),
    ("sharedassets0.assets", 238, "SelectorScreen_Quit2"),
    ("sharedassets0.assets", 41, "SelectorScreen_Help1"),
    ("sharedassets0.assets", 200, "SelectorScreen_Help2"),
    ("sharedassets0.assets", 126, "SelectorScreen_Options1"),
    ("sharedassets0.assets", 208, "SelectorScreen_Options2"),
    ("sharedassets0.assets", 50, "SelectorScreen_Almanac"),
    ("sharedassets0.assets", 101, "SelectorScreen_AlmanacHighlight"),
    ("sharedassets0.assets", 21, "Achievements_pedestal"),
    ("sharedassets0.assets", 201, "Achievements_pedestal_press"),
    ("sharedassets0.assets", 103, "SelectorScreen_StartAdventure_Button1"),
    ("sharedassets0.assets", 56, "SelectorScreen_StartAdventure_Highlight"),
    ("sharedassets0.assets", 71, "SelectorScreen_Vasebreaker_button"),
    ("sharedassets0.assets", 133, "SelectorScreen_vasebreaker_highlight"),
    ("sharedassets0.assets", 182, "SelectorScreen_Challenges_button"),
    ("sharedassets0.assets", 96, "SelectorScreen_Challenges_highlight"),
    ("sharedassets0.assets", 175, "SelectorScreen_Survival_button"),
    ("sharedassets0.assets", 165, "SelectorScreen_Survival_highlight"),
    ("sharedassets0.assets", 57, "SelectorScreen_WoodSign1"),
    ("sharedassets0.assets", 192, "selectorscreen_achievements_bg"),
    ("sharedassets0.assets", 222, "SelectorScreen_WoodSign3_1"),
    ("sharedassets0.assets", 242, "options_menuback"),
    ("sharedassets1.assets", 436, "StartReady"),
    ("sharedassets1.assets", 506, "StartSet"),
    ("sharedassets1.assets", 234, "StartPlant"),
    ("sharedassets1.assets", 358, "ZombiesWon"),
]


def load_font(size: int, sans: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT_SANS if sans else FONT_BOLD, max(8, int(size)))


def inpaint_nearest(im: Image.Image, mask_bool: np.ndarray, blur_radius: float = 1.2) -> Image.Image:
    """Fill masked RGB pixels from nearest unmasked opaque pixels, preserving original alpha."""
    arr = np.array(im.convert("RGBA"))
    alpha = arr[:, :, 3]
    valid = (~mask_bool) & (alpha > 200)
    if not np.any(valid):
        return im.copy()
    _, (iy, ix) = distance_transform_edt(~valid, return_indices=True)
    filled = arr.copy()
    filled[mask_bool, :3] = arr[iy[mask_bool], ix[mask_bool], :3]
    if blur_radius > 0:
        blurred = np.array(Image.fromarray(filled[:, :, :3]).filter(ImageFilter.GaussianBlur(blur_radius)))
        filled[mask_bool, :3] = blurred[mask_bool]
    return Image.fromarray(filled, "RGBA")


def draw_fitted_text(
    canvas: Image.Image,
    text: str,
    box: tuple[int, int, int, int],
    fill: tuple[int, int, int, int],
    stroke_fill: tuple[int, int, int, int] = (18, 20, 26, 255),
    stroke_width: int = 2,
    angle: float = 0.0,
    max_size: int = 48,
    min_size: int = 10,
    sans: bool = False,
    shadow: tuple[int, int, tuple[int, int, int, int]] | None = None,
    glow: tuple[int, int, int, int] | None = None,
) -> None:
    x0, y0, x1, y1 = box
    bw, bh = max(1, x1 - x0), max(1, y1 - y0)
    lines = text.split("\n")

    chosen_font = load_font(min_size, sans=sans)
    for sz in range(max_size, min_size - 1, -1):
        f = load_font(sz, sans=sans)
        tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
        widths = []
        heights = []
        for ln in lines:
            bb = tmp.textbbox((0, 0), ln, font=f, stroke_width=stroke_width)
            widths.append(bb[2] - bb[0])
            heights.append(bb[3] - bb[1])
        total_w = max(widths) if widths else 0
        total_h = sum(heights) + max(0, len(lines) - 1) * max(2, sz // 6)
        if total_w <= bw * 0.94 and total_h <= bh * 0.92:
            chosen_font = f
            break

    # Render onto oversized transparent layer so rotation never clips
    pad = max(24, int(max(bw, bh) * 0.35))
    layer = Image.new("RGBA", (bw + pad * 2, bh + pad * 2), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)

    line_boxes = [draw.textbbox((0, 0), ln, font=chosen_font, stroke_width=stroke_width) for ln in lines]
    line_heights = [bb[3] - bb[1] for bb in line_boxes]
    gap = max(2, chosen_font.size // 6)
    total_h = sum(line_heights) + max(0, len(lines) - 1) * gap
    cy = pad + (bh - total_h) / 2.0

    for ln, bb, lh in zip(lines, line_boxes, line_heights):
        lw = bb[2] - bb[0]
        cx = pad + (bw - lw) / 2.0 - bb[0]
        ty = cy - bb[1]
        if glow:
            gl = Image.new("RGBA", layer.size, (0, 0, 0, 0))
            gd = ImageDraw.Draw(gl)
            gd.text((cx, ty), ln, font=chosen_font, fill=glow, stroke_width=stroke_width + 2, stroke_fill=glow)
            gl = gl.filter(ImageFilter.GaussianBlur(2.2))
            layer.alpha_composite(gl)
        if shadow:
            sx, sy, sc = shadow
            draw.text((cx + sx, ty + sy), ln, font=chosen_font, fill=sc, stroke_width=stroke_width, stroke_fill=sc)
        draw.text((cx, ty), ln, font=chosen_font, fill=fill, stroke_width=stroke_width, stroke_fill=stroke_fill)
        cy += lh + gap

    if abs(angle) > 0.01:
        layer = layer.rotate(angle, resample=Image.Resampling.BICUBIC, expand=False)
    canvas.alpha_composite(layer, (x0 - pad, y0 - pad))


def make_small_menu_label(size: tuple[int, int], text: str, highlight: bool) -> Image.Image:
    w, h = size
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    if highlight:
        fill = (65, 255, 75, 255)
        stroke = (10, 60, 14, 255)
        glow = (50, 255, 80, 170)
    else:
        fill = (165, 175, 185, 255)
        stroke = (32, 36, 44, 255)
        glow = None
    draw_fitted_text(
        im, text, (1, 1, w - 1, h - 1),
        fill=fill, stroke_fill=stroke, stroke_width=1,
        max_size=max(11, h - 4), min_size=8, glow=glow,
    )
    return im


def make_stone_button(orig: Image.Image, text: str, highlight: bool, angle: float, y_frac=(0.20, 0.80), x_frac=(0.10, 0.90)) -> Image.Image:
    arr = np.array(orig.convert("RGBA"))
    h, w = arr.shape[:2]
    r, g, b, a = arr[:, :, 0].astype(int), arr[:, :, 1].astype(int), arr[:, :, 2].astype(int), arr[:, :, 3]
    # Dark carved Chinese characters on stone have low luminance inside opaque interior
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    yy, xx = np.mgrid[0:h, 0:w]
    in_roi = (yy >= int(h * 0.07)) & (yy <= int(h * 0.88)) & (xx >= int(w * 0.08)) & (xx <= int(w * 0.92))
    # Only erase interior dark glyphs (preserve outer stone outline near alpha boundary)
    opaque = a > 220
    eroded_opaque = ~binary_dilation(~opaque, iterations=5)
    mask = in_roi & eroded_opaque & (lum < 78)
    mask = binary_dilation(mask, iterations=2) & eroded_opaque
    base = inpaint_nearest(orig, mask, blur_radius=1.5)

    if highlight:
        fill = (255, 245, 160, 255)
        stroke = (32, 24, 10, 255)
        glow = (120, 255, 120, 130)
    else:
        fill = (34, 38, 46, 255)
        stroke = (155, 165, 180, 140)
        glow = None
    box = (int(w * x_frac[0]), int(h * y_frac[0]), int(w * x_frac[1]), int(h * y_frac[1]))
    draw_fitted_text(
        base, text, box,
        fill=fill, stroke_fill=stroke, stroke_width=2,
        angle=angle, max_size=40, min_size=12,
        shadow=(1, 2, (15, 18, 24, 180)), glow=glow,
    )
    return base


def make_almanac_book(orig: Image.Image, text: str, highlight: bool) -> Image.Image:
    arr = np.array(orig.convert("RGBA"))
    h, w = arr.shape[:2]
    # Cover Chinese text on the book cover (center region)
    yy, xx = np.mgrid[0:h, 0:w]
    r, g, b, a = arr[:, :, 0].astype(int), arr[:, :, 1].astype(int), arr[:, :, 2].astype(int), arr[:, :, 3]
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    roi = (yy >= int(h * 0.14)) & (yy <= int(h * 0.72)) & (xx >= int(w * 0.24)) & (xx <= int(w * 0.80)) & (a > 200)
    mask = binary_dilation(roi & (lum < 120), iterations=2) & roi
    base = inpaint_nearest(orig, mask, blur_radius=1.0)
    fill = (120, 45, 12, 255) if not highlight else (255, 235, 120, 255)
    stroke = (240, 210, 140, 180) if not highlight else (90, 35, 8, 255)
    draw_fitted_text(
        base, text, (int(w * 0.20), int(h * 0.22), int(w * 0.82), int(h * 0.68)),
        fill=fill, stroke_fill=stroke, stroke_width=1,
        angle=-11.0, max_size=18, min_size=9,
    )
    return base


def make_achievements_pedestal(orig: Image.Image, text: str, highlight: bool) -> Image.Image:
    arr = np.array(orig.convert("RGBA"))
    h, w = arr.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    r, g, b, a = arr[:, :, 0].astype(int), arr[:, :, 1].astype(int), arr[:, :, 2].astype(int), arr[:, :, 3]
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    roi = (yy >= int(h * 0.56)) & (yy <= int(h * 0.92)) & (xx >= int(w * 0.30)) & (xx <= int(w * 0.90)) & (a > 200)
    # Normal has dark text, highlight has yellow text with dark outline
    text_pix = (lum < 82) if not highlight else ((lum < 75) | ((r > 125) & (g > 115) & (b < 145)))
    mask = binary_dilation(roi & text_pix, iterations=3) & roi
    base = inpaint_nearest(orig, mask, blur_radius=1.2)
    fill = (25, 28, 34, 255) if not highlight else (255, 240, 110, 255)
    stroke = (140, 150, 165, 130) if not highlight else (35, 28, 10, 255)
    draw_fitted_text(
        base, text, (int(w * 0.30), int(h * 0.62), int(w * 0.92), int(h * 0.90)),
        fill=fill, stroke_fill=stroke, stroke_width=1,
        angle=13.0, max_size=20, min_size=10,
    )
    return base


def make_wood_sign_welcome(orig: Image.Image, text: str) -> Image.Image:
    arr = np.array(orig.convert("RGBA"))
    h, w = arr.shape[:2]
    r, g, b, a = arr[:, :, 0].astype(int), arr[:, :, 1].astype(int), arr[:, :, 2].astype(int), arr[:, :, 3]
    yy, xx = np.mgrid[0:h, 0:w]
    roi = (yy >= int(h * 0.48)) & (yy <= int(h * 0.72)) & (xx >= int(w * 0.18)) & (xx <= int(w * 0.82)) & (a > 200)
    # Greenish text "欢迎回来"
    mask = binary_dilation(roi & (g > r + 15) & (g > b + 10), iterations=2) & roi
    base = inpaint_nearest(orig, mask, blur_radius=1.2)
    draw_fitted_text(
        base, text, (int(w * 0.12), int(h * 0.39), int(w * 0.88), int(h * 0.60)),
        fill=(245, 230, 165, 255), stroke_fill=(45, 28, 12, 255), stroke_width=2,
        max_size=21, min_size=10,
    )
    return base


def make_achievements_bg(orig: Image.Image, back_text: str, title_text: str) -> Image.Image:
    arr = np.array(orig.convert("RGBA"))
    h, w = arr.shape[:2]
    r, g, b, a = arr[:, :, 0].astype(int), arr[:, :, 1].astype(int), arr[:, :, 2].astype(int), arr[:, :, 3]
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    yy, xx = np.mgrid[0:h, 0:w]
    # Left stone: 返回 ; Center stone: 成就
    roi_back = (yy >= int(h * 0.25)) & (yy <= int(h * 0.65)) & (xx >= int(w * 0.12)) & (xx <= int(w * 0.28))
    roi_title = (yy >= int(h * 0.22)) & (yy <= int(h * 0.66)) & (xx >= int(w * 0.35)) & (xx <= int(w * 0.65))
    mask_back = binary_dilation(roi_back & (lum < 90), iterations=3) & roi_back
    mask_title = binary_dilation(roi_title & (((r > 125) & (g > 90) & (b < 110)) | (lum < 78)), iterations=3) & roi_title
    base = inpaint_nearest(orig, mask_back | mask_title, blur_radius=1.4)
    draw_fitted_text(
        base, back_text, (int(w * 0.12), int(h * 0.28), int(w * 0.28), int(h * 0.62)),
        fill=(32, 34, 40, 255), stroke_fill=(170, 165, 155, 160), stroke_width=1,
        angle=10.0, max_size=22, min_size=11,
    )
    draw_fitted_text(
        base, title_text, (int(w * 0.32), int(h * 0.24), int(w * 0.68), int(h * 0.64)),
        fill=(255, 220, 90, 255), stroke_fill=(48, 30, 10, 255), stroke_width=2,
        max_size=34, min_size=14,
    )
    return base


def make_logo_sign(orig: Image.Image, line1: str, line2: str) -> Image.Image:
    # Keep the wooden plank border of SelectorScreen_WoodSign3 1 (279x83), clean interior and paint crisp 2-line PvZ Golden Spatula banner
    w, h = orig.size
    arr = np.array(orig.convert("RGBA"))
    # Create clean wooden plaque from original shape
    a = arr[:, :, 3]
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(out)
    # Draw warm wooden board with dark border
    draw.rounded_rectangle([6, 8, w - 6, h - 8], radius=12, fill=(104, 68, 38, 255), outline=(44, 26, 12, 255), width=4)
    draw.rounded_rectangle([11, 13, w - 11, h - 13], radius=8, fill=(128, 86, 48, 255), outline=(82, 50, 24, 255), width=2)
    draw_fitted_text(
        out, line1, (14, 12, w - 14, int(h * 0.54)),
        fill=(145, 255, 70, 255), stroke_fill=(22, 48, 12, 255), stroke_width=2,
        max_size=24, min_size=11, shadow=(1, 2, (20, 14, 8, 200)),
    )
    draw_fitted_text(
        out, line2, (14, int(h * 0.48), w - 14, h - 12),
        fill=(255, 224, 72, 255), stroke_fill=(65, 32, 6, 255), stroke_width=2,
        max_size=22, min_size=11, shadow=(1, 2, (20, 14, 8, 200)),
    )
    return out


def make_options_menuback(orig: Image.Image, title: str) -> Image.Image:
    arr = np.array(orig.convert("RGBA"))
    h, w = arr.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    # Header arch strip where "游戏菜单" is carved
    roi = (yy >= int(h * 0.115)) & (yy <= int(h * 0.195)) & (xx >= int(w * 0.28)) & (xx <= int(w * 0.72))
    r, g, b = arr[:, :, 0].astype(int), arr[:, :, 1].astype(int), arr[:, :, 2].astype(int)
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    # Replace the carved text band smoothly
    mask = binary_dilation(roi & ((lum < 95) | (lum > 145)), iterations=2) & roi
    base = inpaint_nearest(orig, mask, blur_radius=1.5)
    draw_fitted_text(
        base, title, (int(w * 0.24), int(h * 0.112), int(w * 0.76), int(h * 0.198)),
        fill=(215, 220, 232, 255), stroke_fill=(45, 48, 60, 255), stroke_width=2,
        max_size=26, min_size=13,
    )
    return base


def make_start_sfx(size: tuple[int, int], text: str) -> Image.Image:
    w, h = size
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw_fitted_text(
        im, text, (8, 8, w - 8, h - 8),
        fill=(255, 48, 32, 255), stroke_fill=(15, 10, 10, 255), stroke_width=5,
        angle=-2.5, max_size=74, min_size=22,
        shadow=(4, 5, (0, 0, 0, 175)),
    )
    return im


def make_zombies_won(size: tuple[int, int], text: str) -> Image.Image:
    w, h = size
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw_fitted_text(
        im, text, (24, 24, w - 24, h - 24),
        fill=(128, 255, 42, 255), stroke_fill=(16, 48, 8, 255), stroke_width=6,
        angle=-3.0, max_size=82, min_size=28,
        shadow=(6, 8, (0, 0, 0, 200)), glow=(90, 255, 30, 110),
    )
    return im


def generate_one(lang: str, sf: str, pid: int, name: str, orig: Image.Image) -> Image.Image:
    is_en = lang == "en"
    if pid == 14:
        return make_small_menu_label(orig.size, "QUIT" if is_en else "THOÁT", False)
    if pid == 238:
        return make_small_menu_label(orig.size, "QUIT" if is_en else "THOÁT", True)
    if pid == 41:
        return make_small_menu_label(orig.size, "HELP" if is_en else "TRỢ GIÚP", False)
    if pid == 200:
        return make_small_menu_label(orig.size, "HELP" if is_en else "TRỢ GIÚP", True)
    if pid == 126:
        return make_small_menu_label(orig.size, "OPTIONS" if is_en else "CÀI ĐẶT", False)
    if pid == 208:
        return make_small_menu_label(orig.size, "OPTIONS" if is_en else "CÀI ĐẶT", True)
    if pid == 50:
        return make_almanac_book(orig, "ALMANAC" if is_en else "CẨM NANG", False)
    if pid == 101:
        return make_almanac_book(orig, "ALMANAC" if is_en else "CẨM NANG", True)
    if pid == 21:
        return make_achievements_pedestal(orig, "ACHIEVE" if is_en else "THÀNH TỰU", False)
    if pid == 201:
        return make_achievements_pedestal(orig, "ACHIEVE" if is_en else "THÀNH TỰU", True)
    if pid == 103:
        return make_stone_button(orig, "ADVENTURE" if is_en else "PHIÊU LƯU", False, angle=-5.5, y_frac=(0.24, 0.84))
    if pid == 56:
        return make_stone_button(orig, "ADVENTURE" if is_en else "PHIÊU LƯU", True, angle=-5.5, y_frac=(0.24, 0.84))
    if pid == 71:
        return make_stone_button(orig, "SURVIVAL" if is_en else "SINH TỒN", False, angle=-11.0, y_frac=(0.18, 0.82))
    if pid == 133:
        return make_stone_button(orig, "SURVIVAL" if is_en else "SINH TỒN", True, angle=-11.0, y_frac=(0.18, 0.82))
    if pid == 182:
        return make_stone_button(orig, "PUZZLE" if is_en else "GIẢI ĐỐ", False, angle=-10.0, y_frac=(0.18, 0.82))
    if pid == 96:
        return make_stone_button(orig, "PUZZLE" if is_en else "GIẢI ĐỐ", True, angle=-10.0, y_frac=(0.18, 0.82))
    if pid == 175:
        return make_stone_button(orig, "MINI-GAMES" if is_en else "MINI-GAME", False, angle=-9.5, y_frac=(0.18, 0.82))
    if pid == 165:
        return make_stone_button(orig, "MINI-GAMES" if is_en else "MINI-GAME", True, angle=-9.5, y_frac=(0.18, 0.82))
    if pid == 57:
        return make_wood_sign_welcome(orig, "WELCOME BACK" if is_en else "CHÀO MỪNG TRỞ LẠI")
    if pid == 192:
        return make_achievements_bg(orig, "BACK" if is_en else "QUAY LẠI", "ACHIEVEMENTS" if is_en else "THÀNH TỰU")
    if pid == 222:
        return make_logo_sign(
            orig,
            "PLANTS VS ZOMBIES" if is_en else "PLANTS VS ZOMBIES",
            "GOLDEN SPATULA" if is_en else "XẺNG VÀNG",
        )
    if pid == 242:
        return make_options_menuback(orig, "OPTIONS" if is_en else "CÀI ĐẶT")
    if sf == "sharedassets1.assets" and pid == 436:
        return make_start_sfx(orig.size, "READY..." if is_en else "CHUẨN BỊ...")
    if sf == "sharedassets1.assets" and pid == 506:
        return make_start_sfx(orig.size, "SET..." if is_en else "SẴN SÀNG...")
    if sf == "sharedassets1.assets" and pid == 234:
        return make_start_sfx(orig.size, "PLANT!" if is_en else "CHIẾN!")
    if sf == "sharedassets1.assets" and pid == 358:
        return make_zombies_won(orig.size, "THE ZOMBIES\nATE YOUR\nBRAINS!" if is_en else "ZOMBIE ĐÃ\nĂN NÃO\nCỦA BẠN!")
    raise ValueError(f"Unhandled texture: {sf}#{pid} {name}")


def save_qa_sheet(items: list[tuple[str, Image.Image]], out_path: Path):
    cols, rows = 5, (len(items) + 4) // 5
    cw, ch = 260, 190
    sheet = Image.new("RGB", (cols * cw, rows * ch), (28, 30, 36))
    draw = ImageDraw.Draw(sheet)
    for idx, (lbl, im) in enumerate(items):
        r, c = divmod(idx, cols)
        x0, y0 = c * cw, r * ch
        im2 = im.convert("RGBA")
        im2.thumbnail((cw - 16, ch - 34))
        bg = Image.new("RGBA", im2.size, (52, 56, 66, 255))
        bg.alpha_composite(im2)
        sheet.paste(bg.convert("RGB"), (x0 + (cw - bg.width) // 2, y0 + 26 + (ch - 34 - bg.height) // 2))
        draw.rectangle([x0, y0, x0 + cw - 1, y0 + ch - 1], outline=(76, 82, 94))
        draw.text((x0 + 6, y0 + 5), lbl[:34], fill=(235, 240, 250))
    sheet.save(out_path)


def main():
    target_map = {(sf, pid): name for sf, pid, name in TARGETS}
    with zipfile.ZipFile(APK) as z:
        env = UnityPy.load(z.read("assets/bin/Data/data.unity3d"))

    orig_imgs = {}
    for obj in env.objects:
        key = (obj.assets_file.name, obj.path_id)
        if obj.type.name == "Texture2D" and key in target_map:
            d = obj.read()
            im = d.image.convert("RGBA")
            orig_imgs[key] = im
            im.save(ORIG_DIR / f"{key[0]}__{key[1]}__{target_map[key]}.png")

    assert len(orig_imgs) == len(TARGETS), f"Expected {len(TARGETS)} textures, found {len(orig_imgs)}"

    manifest = []
    en_sheet_items, vi_sheet_items = [], []
    for sf, pid, name in TARGETS:
        orig = orig_imgs[(sf, pid)]
        fname = f"{sf}__{pid}__{name}.png"
        en_im = generate_one("en", sf, pid, name, orig)
        vi_im = generate_one("vi", sf, pid, name, orig)
        assert en_im.size == orig.size and vi_im.size == orig.size
        en_im.save(EN_DIR / fname)
        vi_im.save(VI_DIR / fname)
        en_sheet_items.append((f"#{pid} {name}", en_im))
        vi_sheet_items.append((f"#{pid} {name}", vi_im))
        manifest.append({
            "file": sf,
            "path_id": pid,
            "name": name,
            "width": orig.width,
            "height": orig.height,
            "filename": fname,
        })

    (WORK / "tex_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    save_qa_sheet(en_sheet_items, SHEET_DIR / "qa_tex_en.png")
    save_qa_sheet(vi_sheet_items, SHEET_DIR / "qa_tex_vi.png")
    print(f"Generated {len(manifest)} EN and {len(manifest)} VI textures + QA sheets!")


if __name__ == "__main__":
    main()
