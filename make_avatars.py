"""Génère 13 photos de profil (1080x1080) passant progressivement de 27 à 28."""
from pathlib import Path
import sys
from PIL import Image, ImageDraw, ImageFont

FONT_PATH = (
    Path(sys.argv[1])
    if len(sys.argv) > 1
    else Path(__file__).with_name("texgyreheros-bold.otf")
)
OUT_DIR = Path("avatars_27_to_28")
OUT_DIR.mkdir(exist_ok=True)

SIZE = 1080
TOTAL = 13  # index 0 = 27 complet, index 12 = 28 complet
FONT_SIZE = 440

font = ImageFont.truetype(str(FONT_PATH), FONT_SIZE)

# Largeur de cellule identique à day_after_day.py
slot = max(font.getlength(d) for d in "0123456789")
top, bottom = font.getbbox("0")[1], font.getbbox("0")[3]
h = bottom - top
step = int(h * 1.15)

start_x = (SIZE - 2 * slot) / 2
start_y = (SIZE - h) // 2

for i in range(TOTAL):
    t = i / (TOTAL - 1)  # 0.0 -> 27, 1.0 -> 28
    img = Image.new("RGB", (SIZE, SIZE), "#000000")
    x = start_x

    for a, b in zip("27", "28"):
        cell = Image.new("RGB", (int(round(slot)), h), "#000000")
        draw = ImageDraw.Draw(cell)
        off = round(t * step) if a != b else 0

        for ch, y in ((a, off), (b, off - step)):
            draw.text(
                ((slot - font.getlength(ch)) / 2, y - top),
                ch,
                font=font,
                fill="#F5F5F7",
            )

        img.paste(cell, (round(x), start_y))
        x += slot

    filename = OUT_DIR / f"avatar_{i + 1:02d}_t{t:.2f}.jpg"
    img.save(filename, quality=95)
    print(f"Généré : {filename}")