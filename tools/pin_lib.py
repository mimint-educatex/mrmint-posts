"""MrMint Pinterest-Pins: 6 Layouts im 2:3-Format (1000x1500). A bis C seit 11/2026, D bis F ab 12/2026 fuer Wiederholungs-Pins.

mockup   : Kopfband mit Titel, Cover vorn + 2 Innenseiten gefächert, 3 Fakten-Chips
nutzen   : große Aussage, Ausschnitt aus dem Material, Checkliste mit 4 Punkten
einblick : Titel, 3 Seiten nebeneinander mit Beschriftung (z. B. Auftrag/Tipps/Lösung)
aufgabe  : D, Quiz-Aufhaenger "Kannst du das?", grosser Aufgabenausschnitt, Loesung-inklusive-Band
vergleich: E, Aufgabe links, Loesung rechts, Pfeil dazwischen
checkliste: F, dunkler Hintergrund, Cover links, 5 Haekchen-Punkte rechts (Das steckt drin)
"""
import os
import fitz
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
MOCHIY = os.path.join(HERE, "MochiyPopOne-Regular.ttf")
LOGO = os.path.join(HERE, "mrmint-logo.png")
POP = "/usr/share/fonts/truetype/google-fonts/Poppins-{}.ttf"
PETROL, DARK, BG, WHITE, MINT = "#2CA89E", "#14503F", "#EEF6F5", "#FFFFFF", "#BFE6E2"
W, H = 1000, 1500


def F(path, size):
    return ImageFont.truetype(path, size)


def pop(style, size):
    return F(POP.format(style), size)


def page_img(pdf, pno, width, clip=None):
    """Seite pno (1-basiert) rendern; clip = (x0,y0,x1,y1) in PDF-Punkten.
    pno darf auch ein Bildpfad (z. B. Paket-Titelblatt) oder ein Tupel (pdfpfad, seite) sein."""
    if isinstance(pno, str):
        im = Image.open(pno).convert("RGB")
        return im.resize((width, int(im.height * width / im.width)), Image.LANCZOS)
    if isinstance(pno, tuple):
        pdf, pno = pno
    pg = fitz.open(pdf)[pno - 1]
    rect = fitz.Rect(*clip) if clip else pg.rect
    z = width / rect.width
    pix = pg.get_pixmap(matrix=fitz.Matrix(z, z), clip=rect)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def card(img, border=3, shadow=18):
    w, h = img.size
    out = Image.new("RGBA", (w + shadow * 2, h + shadow * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([shadow, shadow + 8, w + shadow, h + shadow + 8], fill=(0, 0, 0, 90))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(shadow / 2)))
    fr = img.convert("RGBA")
    ImageDraw.Draw(fr).rectangle([0, 0, w - 1, h - 1], outline="#222222", width=border)
    out.alpha_composite(fr, (shadow, shadow))
    return out


def fit(d, text, path, max_w, start, min_size=40):
    s = start
    while s > min_size:
        f = F(path, s)
        if max(d.textlength(l, font=f) for l in text.split("\n")) <= max_w:
            return f
        s -= 4
    return F(path, min_size)


def label(d, text, x=60, y=48, fill=DARK):
    f = pop("Bold", 30)
    d.rounded_rectangle([x, y, x + d.textlength(text, font=f) + 44, y + 52], radius=26, fill=fill)
    d.text((x + 22, y + 6), text, font=f, fill=WHITE)


def chips(d, items, y=1240):
    size = 34
    while True:
        f = pop("Bold", size)
        widths = [d.textlength(t, font=f) + 80 for t in items]
        if sum(widths) + 20 * (len(items) - 1) <= W - 120 or size <= 24:
            break
        size -= 2
    gap = (W - 120 - sum(widths)) / max(len(items) - 1, 1)
    x = 60
    for t, w in zip(items, widths):
        d.rounded_rectangle([x, y, x + w, y + 64], radius=32, fill=WHITE, outline=PETROL, width=4)
        d.ellipse([x + 18, y + 20, x + 42, y + 44], fill=PETROL)
        d.text((x + 56, y + 32), t, font=f, fill=DARK, anchor="lm")
        x += w + gap


def footer(im, d, line1, line2="Unterrichtsmaterial von MrMint auf eduki"):
    d.rectangle([0, 1340, W, H], fill=DARK)
    logo = Image.open(LOGO).convert("RGBA")
    logo.thumbnail((165, 134))
    bg = Image.new("RGBA", (logo.width + 16, logo.height + 16), WHITE)
    m = Image.new("L", bg.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, bg.width, bg.height], radius=20, fill=255)
    bg.alpha_composite(logo, (8, 8))
    im.paste(bg, (50, 1352), m)
    d.text((262, 1368), line1, font=pop("Bold", 40), fill=WHITE)
    d.text((262, 1422), line2, font=pop("Medium", 30), fill=MINT)


STICKER = "material"  # eduki-Sticker: material | neu | tipp | eduki | None (ausschalten)
STICKER_DIR = os.path.join(HERE, "sticker")


def add_sticker(im, kind, size=150, angle=-10):
    """Offizieller eduki-Sticker, max. 1 pro Pin, oben rechts am Rand des Kopfbands."""
    if not kind:
        return im
    s = Image.open(os.path.join(STICKER_DIR, kind + ".png")).convert("RGBA")
    s = s.resize((size, size), Image.LANCZOS).rotate(angle, resample=Image.BICUBIC, expand=True)
    im = im.convert("RGBA")
    im.paste(s, (W - s.width - 10, 8), s)
    return im


def save(im, out):
    im = add_sticker(im, STICKER)
    im.convert("RGB").save(out, quality=92)
    return out


def mockup(pdf, pages, fach, titel, untertitel, fakten, fuss, out):
    im = Image.new("RGBA", (W, H), BG)
    d = ImageDraw.Draw(im)
    tf = fit(d, titel, MOCHIY, W - 120, 120)
    tb = d.multiline_textbbox((60, 150), titel, font=tf, spacing=10)
    while tb[3] > 420 and tf.size > 70:
        tf = F(MOCHIY, tf.size - 4)
        tb = d.multiline_textbbox((60, 150), titel, font=tf, spacing=10)
    d.rectangle([0, 0, W, 430], fill=PETROL)
    label(d, fach)
    d.multiline_text((60, 150), titel, font=tf, fill=WHITE, spacing=10)
    d.text((62, 448), untertitel, font=fit(d, untertitel, POP.format("Bold"), W - 124, 38, 28), fill=DARK)
    for pno, a, (x, y) in zip(pages[1:], [8, -7], [(470, 540), (40, 560)]):
        c = card(page_img(pdf, pno, 420)).rotate(a, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(c, (x, y))
    fr = card(page_img(pdf, pages[0], 520))
    im.alpha_composite(fr, ((W - fr.width) // 2, 505))
    chips(d, fakten)
    footer(im, d, fuss)
    return save(im, out)


def nutzen(pdf, fach, frage, antwort, bild, punkte, fuss, out):
    """bild = (seite, clip) Ausschnitt; punkte = 4 kurze Zeilen."""
    im = Image.new("RGBA", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 570], fill=DARK)
    label(d, fach, fill=PETROL)
    tf = fit(d, frage, MOCHIY, W - 120, 104)
    d.multiline_text((60, 135), frage, font=tf, fill=WHITE, spacing=8)
    tb = d.multiline_textbbox((60, 135), frage, font=tf, spacing=8)
    af = fit(d, antwort, MOCHIY, W - 160, 92)
    aw = d.textlength(antwort, font=af)
    ab = d.textbbox((0, 0), antwort, font=af)
    y = tb[3] + 30
    d.rounded_rectangle([50, y - 6, 50 + aw + 40, y + ab[3] + 22], radius=24, fill=PETROL)
    d.text((70, y), antwort, font=af, fill=WHITE)
    pno, clip = bild
    img = page_img(pdf, pno, 600, clip)
    if img.height > 330:
        img = img.resize((int(img.width * 330 / img.height), 330))
    c = card(img, border=0)
    im.alpha_composite(c, ((W - c.width) // 2, 600))
    f = pop("Bold", 38)
    y = 640 + c.height
    for p in punkte:
        d.ellipse([70, y + 8, 110, y + 48], fill=PETROL)
        d.line([(80, y + 28), (88, y + 37), (101, y + 19)], fill=WHITE, width=6)
        d.text((134, y + 1), p, font=f, fill=DARK)
        y += 82
    footer(im, d, fuss)
    return save(im, out)


def einblick(pdf, pages, beschriftung, fach, titel, untertitel, fakten, fuss, out, dy=0):
    im = Image.new("RGBA", (W, H), BG)
    d = ImageDraw.Draw(im)
    tf = fit(d, titel, MOCHIY, W - 120, 110)
    tb = d.multiline_textbbox((60, 150), titel, font=tf, spacing=10)
    while tb[3] > 420 and tf.size > 70:
        tf = F(MOCHIY, tf.size - 4)
        tb = d.multiline_textbbox((60, 150), titel, font=tf, spacing=10)
    d.rectangle([0, 0, W, 430], fill=PETROL)
    label(d, fach)
    d.multiline_text((60, 150), titel, font=tf, fill=WHITE, spacing=10)
    d.text((62, 448), untertitel, font=fit(d, untertitel, POP.format("Bold"), W - 124, 38, 28), fill=DARK)
    pw = 280
    xs = [36, 356, 676]
    for pno, x, lab, a in zip(pages, xs, beschriftung, [-3, 0, 3]):
        c = card(page_img(pdf, pno, pw), shadow=14).rotate(a, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(c, (x - 8, 650 + dy))
        f = pop("Bold", 36)
        tw = d.textlength(lab, font=f)
        cx = x + 14 + pw // 2
        d.rounded_rectangle([cx - tw / 2 - 24, 580 + dy, cx + tw / 2 + 24, 636 + dy], radius=28, fill=DARK)
        d.text((cx - tw / 2, 585 + dy), lab, font=f, fill=WHITE)
    chips(d, fakten)
    footer(im, d, fuss)
    return save(im, out)


def aufgabe(pdf, fach, frage, bild, hinweis, fakten, fuss, out, loesung=True):
    """Layout D: Quiz. frage = grosser Aufhaenger (max. 3 Woerter pro Zeile), bild = (seite, clip) grosser Aufgabenausschnitt."""
    im = Image.new("RGBA", (W, H), "#FFF6DD")
    d = ImageDraw.Draw(im)
    label(d, fach, fill=DARK)
    tf = fit(d, frage, MOCHIY, W - 120, 130)
    d.multiline_text((60, 140), frage, font=tf, fill=DARK, spacing=10)
    tb = d.multiline_textbbox((60, 140), frage, font=tf, spacing=10)
    pno, clip = bild
    img = page_img(pdf, pno, 800, clip)
    maxh = 1000 - (tb[3] + 60)
    if img.height > maxh or img.height < 500:
        nh = min(maxh, 700) if img.height > 500 else img.height
        img = img.resize((int(img.width * nh / img.height), nh), Image.LANCZOS)
    c = card(img, border=4, shadow=16)
    free = 1230 - (tb[3] + 40) - (c.height + 110)
    y0 = tb[3] + 40 + max(free // 2, 10)
    im.alpha_composite(c, ((W - c.width) // 2, y0))
    yb = y0 + c.height + 40
    f = pop("Bold", 36)
    tw = d.textlength(hinweis, font=f)
    d.rounded_rectangle([60, yb, 60 + tw + 60, yb + 70], radius=35, fill=PETROL)
    d.text((90, yb + 12), hinweis, font=f, fill=WHITE)
    if loesung:
        f2 = pop("Bold", 30)
        t2 = "Lösung inklusive"
        w2 = d.textlength(t2, font=f2) + 44
        d.rounded_rectangle([W - 60 - w2, yb, W - 60, yb + 70], radius=35, fill=DARK)
        d.text((W - 60 - w2 + 22, yb + 16), t2, font=f2, fill=WHITE)
    chips(d, fakten, y=1250)
    footer(im, d, fuss)
    return save(im, out)


def vergleich(pdf, seiten, fach, titel, untertitel, fakten, fuss, out, clips=(None, None)):
    """Layout E: seiten = (Aufgabenseite, Loesungsseite), zwei grosse Karten nebeneinander mit Pfeil."""
    im = Image.new("RGBA", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 400], fill=DARK)
    label(d, fach, fill=PETROL)
    tf = fit(d, titel, MOCHIY, W - 120, 120)
    d.multiline_text((60, 135), titel, font=tf, fill=WHITE, spacing=10)
    d.text((62, 420), untertitel, font=fit(d, untertitel, POP.format("Bold"), W - 124, 38, 28), fill=DARK)
    for (pno, x, lab, a, col, clip) in [(seiten[0], 40, "Aufgabe", -2, PETROL, clips[0]), (seiten[1], 520, "Lösung", 2, DARK, clips[1])]:
        img = page_img(pdf, pno, 420, clip)
        if img.height > 640:
            img = img.resize((int(img.width * 640 / img.height), 640), Image.LANCZOS)
        c = card(img, shadow=14).rotate(a, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(c, (x, 560))
        f = pop("Bold", 40)
        tw = d.textlength(lab, font=f)
        cx = x + 20 + 210
        d.rounded_rectangle([cx - tw / 2 - 28, 490, cx + tw / 2 + 28, 548], radius=29, fill=col)
        d.text((cx - tw / 2, 497), lab, font=f, fill=WHITE)
    d.polygon([(478, 850), (522, 850), (522, 830), (556, 870), (522, 910), (522, 890), (478, 890)], fill=PETROL)
    chips(d, fakten, y=1250)
    footer(im, d, fuss)
    return save(im, out)


def checkliste(pdf, pno, fach, titel, untertitel, punkte, fuss, out, clip=None):
    """Layout F: dunkler Hintergrund, Cover links, bis 5 Haekchen-Punkte rechts."""
    im = Image.new("RGBA", (W, H), DARK)
    d = ImageDraw.Draw(im)
    label(d, fach, fill=PETROL)
    tf = fit(d, titel, MOCHIY, W - 120, 124)
    d.multiline_text((60, 135), titel, font=tf, fill=WHITE, spacing=10)
    tb = d.multiline_textbbox((60, 135), titel, font=tf, spacing=10)
    d.text((62, tb[3] + 24), untertitel, font=fit(d, untertitel, POP.format("Bold"), W - 124, 38, 28), fill=MINT)
    top = tb[3] + 110
    img = page_img(pdf, pno, 400, clip)
    if img.height > 720:
        img = img.resize((int(img.width * 720 / img.height), 720), Image.LANCZOS)
    c = card(img, shadow=14).rotate(-3, expand=True, resample=Image.BICUBIC)
    im.alpha_composite(c, (30, top))
    f = pop("Bold", 34)
    while f.size > 24 and max(d.textlength(l, font=f) for p in punkte for l in p.split("\n")) > 395:
        f = pop("Bold", f.size - 2)
    y = top + 10
    for p in punkte[:5]:
        d.rounded_rectangle([470, y, 960, y + 120], radius=26, fill=WHITE)
        d.ellipse([486, y + 38, 530, y + 82], fill=PETROL)
        d.line([(496, y + 61), (504, y + 70), (519, y + 50)], fill=WHITE, width=6)
        lines = p.split("\n")
        ty = y + 60 - 22 * len(lines)
        for l in lines:
            d.text((546, ty), l, font=f, fill=DARK)
            ty += 44
        y += 140
    footer(im, d, fuss)
    return save(im, out)
