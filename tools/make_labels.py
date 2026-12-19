# Draws the "Sl. No" labels in extension/labels: handwriting-style ink on a transparent background.
# Every picture is the same width, so the panel's single label width gives the same text size on every sheet.
# Usage: py -3 -I tools/make_labels.py extension/labels [preview.png]
import sys, os, random
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]; PREVIEW = sys.argv[2] if len(sys.argv) > 2 else None
FONT = 'C:/Windows/Fonts/Inkfree.ttf'
INK = (22, 24, 38)
W, SIZE, LINE_H = 1250, 58, 92
PEN = 2          # extra stroke width in pixels: a thicker pen than the font's own line

PASS12 = 'XIIth/Equivalent pass certificate'
MARKS12 = 'XIIth/Equivalent Marksheet'
L = {
    'dob': 'Sl. No 3, Date of Birth proof', 'm10': 'Sl. No 4, Xth Marksheet', 'p10': 'Sl. No 5, Xth Pass certificate',
    'bvc10': 'Sl. No 6, Board Verification for Xth Qualification',
    'p12': f'Sl. No 7, {PASS12}', 'bvc12': 'Sl. No 8, Board Verification for XIIth/Equivalent Qualification',
    'm12': f'Sl. No 9, {MARKS12}', 'uid': 'Sl. No 10, UID Aadhar card', 'addr': 'Sl. No 11, Copy of proof of permanent address',
    # NIOS layout (16 rows)
    'n8': 'Sl. No 8, Physics pass certificate', 'n9': 'Sl. No 9, Maths pass certificate', 'n13': f'Sl. No 13, {MARKS12}',
    'n15': 'Sl. No 15, UID Aadhar card', 'n16': 'Sl. No 16, Copy of proof of permanent address',
}
LABELS = {
    'sl3_5': ['dob', 'p10'], 'sl3_4_5': ['dob', 'm10', 'p10'], 'sl4': ['m10'], 'sl6': ['bvc10'],
    'sl7': ['p12'], 'sl7_9': ['p12', 'm12'], 'sl8': ['bvc12'], 'sl9': ['m12'], 'sl10_11': ['uid', 'addr'],
    'nsl7_8_13': ['p12', 'n8', 'n13'], 'nsl7_9_13': ['p12', 'n9', 'n13'], 'nsl7_13': ['p12', 'n13'],
    'nsl8': ['n8'], 'nsl9': ['n9'], 'nsl8_9': ['n8', 'n9'], 'nsl15_16': ['n15', 'n16'],
    'nsl7_8': ['p12', 'n8'], 'nsl7_9': ['p12', 'n9'], 'nsl13': ['n13'],
}

def write_line(img, text, y, rnd, size):
    d = ImageDraw.Draw(img); x = 18 + rnd.uniform(-4, 4); drift = 0
    for ch in text:
        f = ImageFont.truetype(FONT, round(size + rnd.uniform(-2.5, 2.5)))
        drift = max(-4, min(4, drift + rnd.uniform(-1.2, 1.2)))   # baseline wanders a little
        d.text((x, y + drift + rnd.uniform(-1.5, 1.5)), ch, font=f, fill=INK + (255,), stroke_width=PEN, stroke_fill=INK + (255,))
        x += f.getlength(ch) * rnd.uniform(0.97, 1.04) + (6 if ch == ' ' else 0.6 + PEN)
    return x

def label(name, keys):
    for size in range(SIZE, 30, -2):      # a very long line is written a little smaller to fit
        rnd = random.Random(name)          # same picture every time it is built
        img = Image.new('RGBA', (W, LINE_H * len(keys) + 20), (0, 0, 0, 0))
        if all(write_line(img, L[k], 6 + i * LINE_H, rnd, size) < W - 10 for i, k in enumerate(keys)): return img
    raise SystemExit(f'{name}: text does not fit')

os.makedirs(OUT, exist_ok=True)
for name, keys in LABELS.items(): label(name, keys).save(os.path.join(OUT, name + '.png'))
print(len(LABELS), 'labels written to', OUT)

if PREVIEW:
    ims = [(n, Image.open(os.path.join(OUT, n + '.png'))) for n in LABELS]
    sheet = Image.new('RGB', (W + 80, sum(i.height + 70 for _, i in ims) + 40), (250, 250, 247)); d = ImageDraw.Draw(sheet)
    cap = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 26); y = 30
    for n, im in ims:
        d.text((40, y), n + '.png', font=cap, fill=(120, 120, 120)); y += 38
        sheet.paste(im, (40, y), im); y += im.height + 32; d.line([(40, y - 14), (W + 40, y - 14)], fill=(220, 220, 215), width=2)
    sheet.save(PREVIEW)
