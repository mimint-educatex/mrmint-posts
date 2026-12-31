"""MrMint Raetsel-Pins (ab 01/2027): 4 Layouts, 1000x1500, intern doppelt gross gezeichnet.
G geteilt    : links gezeichnetes Motiv, rechts ganze Blattseite. Braucht motiv(im, d).
H grossmotiv : grosses gezeichnetes Motiv, Blatt schraeg dahinter. Braucht motiv(im, d).
I stimmts    : Behauptung in Sprechblase, Stimmt / Stimmt nicht, ganze Seite. Ohne Zeichnung.
J lupe       : Blatt links, Lupe rechts vergroessert eine Stelle. Ohne Zeichnung.
Gemeinsam: titel = 2 Zeilen (Suchbegriff drin), knopf = Button, info = eine Zeile Fakten, farbe = Name aus FARBEN.
blatt = (pdf, seite, clip in PDF-Punkten, zettel); zettel = [((x0,y0,x1,y1), ["Zeile", ...]), ...] verdeckt Loesungen.
Zettel nie benutzen, um Fehler im Blatt zu verstecken. Koordinaten in Pixeln bei 1000x1500.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pin_lib as L
from PIL import Image, ImageDraw, ImageFilter
S = 2
W, H = 1000 * S, 1500 * S
Y, D, P = "#FFD23F", "#14503F", "#2CA89E"
# bg Hintergrund, fg Text, ak Akzent (2. Titelzeile), kf/kt Button, tt Text auf weissen Kacheln
FARBEN = {
    "nacht":   dict(bg="#0A1730", fg="#FFFFFF", ak=Y, kf=Y, kt="#0A1730", tt="#0A1730"),
    "sonne":   dict(bg=Y, fg=D, ak=D, kf=D, kt="#FFFFFF", tt=D),
    "koralle": dict(bg="#E4512F", fg="#FFFFFF", ak="#FFE27A", kf="#FFE27A", kt="#3B1208", tt="#3B1208"),
    "petrol":  dict(bg="#0E6B64", fg="#FFFFFF", ak=Y, kf=Y, kt="#0B3B37", tt="#0B3B37"),
    "violett": dict(bg="#4A2FA6", fg="#FFFFFF", ak=Y, kf=Y, kt="#24135E", tt="#24135E"),
}

def mo(s): return L.F(L.MOCHIY, int(s * S))
def po(s, w="Bold"): return L.pop(w, int(s * S))
def text(d, x, y, t, f, c, a="mm"): d.text((x * S, y * S), t, font=f, fill=c, anchor=a)
def fitf(d, t, mk, maxw, s):
    while d.textlength(t, font=mk(s)) > maxw * S and s > 14: s -= 1
    return mk(s)
def rr(d, b, r, **k):
    if "width" in k: k["width"] *= S
    d.rounded_rectangle([v * S for v in b], r * S, **k)

def basis(farbe):
    im = Image.new("RGBA", (W, H), FARBEN[farbe]["bg"])
    return im, ImageDraw.Draw(im), FARBEN[farbe]

def kopf(d, c, fach, titel):
    f = po(30); w = d.textlength(fach, font=f) / S + 44
    rr(d, (50, 42, 50 + w, 96), 27, fill=c["fg"]); text(d, 50 + w / 2, 69, fach, f, c["bg"])
    for j, t in enumerate(titel):
        text(d, 50, 165 + 118 * j, t, fitf(d, t, mo, 790 if j == 0 else 890, 112), c["ak"] if j else c["fg"], "lm")

def kacheln(d, c, antworten, y=965):
    n = len(antworten); g = 24; kw = (900 - g * (n - 1)) / n
    gr = min(fitf(d, t, po, kw - 112, 48).size for t in antworten) / S
    for i, t in enumerate(antworten):
        x = 50 + i * (kw + g); rr(d, (x, y, x + kw, y + 112), 26, fill="white")
        d.ellipse([(x + 18) * S, (y + 26) * S, (x + 78) * S, (y + 86) * S], fill=Y)
        text(d, x + 48, y + 55, "ABC"[i], po(38), c["tt"]); text(d, x + 92 + (kw - 108) / 2, y + 56, t, po(gr), c["tt"])

def fuss(im, c, knopf, info):
    d = ImageDraw.Draw(im)
    rr(d, (50, 1136, 950, 1296), 80, fill=c["kf"]); text(d, 465, 1216, knopf, fitf(d, knopf, po, 750, 56), c["kt"])
    d.line([(858 * S, 1216 * S), (906 * S, 1216 * S)], fill=c["kt"], width=9 * S)
    d.line([(886 * S, 1195 * S), (907 * S, 1216 * S), (886 * S, 1237 * S)], fill=c["kt"], width=9 * S, joint="curve")
    lo = Image.open(L.LOGO).convert("RGBA"); lo.thumbnail((110 * S, 96 * S))
    rr(d, (50, 1364, 184, 1476), 18, fill="white"); im.alpha_composite(lo, (int(117 * S - lo.width / 2), int(1420 * S - lo.height / 2)))
    text(d, 210, 1398, info, fitf(d, info, po, 730, 36), c["fg"], "lm")
    text(d, 210, 1446, "Unterrichtsmaterial von MrMint auf eduki", po(28, "Medium"), c["fg"], "lm")

def ende(im, out):
    s = Image.open(os.path.join(L.STICKER_DIR, "material.png")).convert("RGBA").resize((120 * S, 120 * S), Image.LANCZOS).rotate(-10, expand=True, resample=Image.BICUBIC)
    sx, sy = 850 * S, 10 * S
    ImageDraw.Draw(im).ellipse([sx + 6 * S, sy + 6 * S, sx + s.width - 6 * S, sy + s.height - 6 * S], fill="white"); im.alpha_composite(s, (sx, sy))
    im.convert("RGB").resize((1000, 1500), Image.LANCZOS).save(out, quality=93); return out

def seite(im, blatt, breite, cx, cy, winkel=-3, stapel=True, y0=350, y1=948):
    """Blattseite mit Zetteln, Schatten und leerer zweiter Seite dahinter; cx, cy = Mitte.
    Passt sich automatisch zwischen y0 (unter der Ueberschrift) und y1 (ueber den Antworten) ein."""
    import math
    pdf, nr, clip, zettel = blatt
    v = (clip[3] - clip[1]) / (clip[2] - clip[0]); a = math.radians(abs(winkel) * (2 if stapel else 1))
    breite = int(min(breite, (y1 - y0 - 12) / (v * math.cos(a) + math.sin(a)))); hh = breite * (v * math.cos(a) + math.sin(a)) / 2 + 6
    cy = min(max(cy, y0 + hh), y1 - hh)
    b = L.page_img(pdf, nr, breite * S, clip); q = ImageDraw.Draw(b); k = b.width / (clip[2] - clip[0])
    for (x0, y0, x1, y1), zs in zettel or []:
        x0, x1 = [(v - clip[0]) * k for v in (x0, x1)]; y0, y1 = [(v - clip[1]) * k for v in (y0, y1)]
        q.rectangle([x0, y0, x1, y1], fill="white"); q.rounded_rectangle([x0 + 5 * S, y0 + 5 * S, x1 - 5 * S, y1 - 5 * S], 12 * S, fill=P)
        for n, z in enumerate(zs): q.text(((x0 + x1) / 2, (y0 + y1) / 2 + (n - (len(zs) - 1) / 2) * 36 * S), z, font=fitf(q, z, po, (x1 - x0) / S - 26, 27 if len(z) > 1 else 90), fill="white", anchor="mm")
    lagen = [(b, winkel, 0, 0)]
    if stapel: lagen.insert(0, (Image.new("RGB", b.size, "white"), winkel * 2, 12, 6))
    for bb, w, dx, dy in lagen:
        c = L.card(bb, shadow=14 * S, border=2 * S).rotate(w, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(c, (int((cx + dx) * S - c.width / 2), int((cy + dy) * S - c.height / 2))) if cx * S - c.width / 2 >= 0 else im.paste(c, (int((cx + dx) * S - c.width / 2), int((cy + dy) * S - c.height / 2)), c)

def geteilt(fach, titel, antworten, blatt, motiv, knopf, info, out, farbe="nacht"):
    """motiv zeichnet in x 0..540, y 370..940."""
    im, d, c = basis(farbe); motiv(im, d); d = ImageDraw.Draw(im)
    kopf(d, c, fach, titel); kacheln(d, c, antworten); fuss(im, c, knopf, info); seite(im, blatt, 400, 752, 639); return ende(im, out)

def grossmotiv(fach, titel, antworten, blatt, motiv, knopf, info, out, farbe="koralle"):
    """Blatt schraeg rechts hinten, motiv zeichnet davor in x 40..620, y 380..930."""
    im, d, c = basis(farbe); kopf(d, c, fach, titel); seite(im, blatt, 400, 745, 640, winkel=5)
    motiv(im, ImageDraw.Draw(im)); d = ImageDraw.Draw(im); kacheln(d, c, antworten); fuss(im, c, knopf, info); return ende(im, out)

def stimmts(fach, titel, behauptung, blatt, knopf, info, out, farbe="petrol"):
    """behauptung = 2 Zeilen (je hoechstens ca. 32 Zeichen); muss durch das Blatt eindeutig wahr oder falsch sein."""
    im, d, c = basis(farbe); kopf(d, c, fach, titel); seite(im, blatt, 420, 755, 850, winkel=3, y0=612, y1=1112); d = ImageDraw.Draw(im)
    n = len(behauptung); zh = 76; y0, y1 = 378, 378 + n * zh + 56
    rr(d, (40, y0, 960, y1), 44, fill="white"); d.polygon([(110 * S, (y1 - 4) * S), (200 * S, (y1 - 4) * S), (100 * S, (y1 + 62) * S)], fill="white")
    gr = min(fitf(d, t, po, 840, 60).size for t in behauptung) / S
    for i, t in enumerate(behauptung): text(d, 84, y0 + 28 + zh * (i + .5), t, po(gr), c["tt"], "lm")
    for t, y, f, z in (("Stimmt", 720, "#1E9E57", 1), ("Stimmt nicht", 890, "#D93A3A", 0)):
        rr(d, (40, y, 530, y + 136), 68, fill=f, outline="white", width=5); m = y + 68
        if z: d.line([(82 * S, m * S), (102 * S, (m + 20) * S), (138 * S, (m - 22) * S)], fill="white", width=11 * S, joint="curve")
        else:
            d.line([(88 * S, (m - 22) * S), (132 * S, (m + 22) * S)], fill="white", width=11 * S); d.line([(132 * S, (m - 22) * S), (88 * S, (m + 22) * S)], fill="white", width=11 * S)
        text(d, 168, m, t, po(46), "white", "lm")
    fuss(im, c, knopf, info); return ende(im, out)

def lupe(fach, titel, antworten, blatt, stelle, knopf, info, out, farbe="violett", ziel=(726, 640), r=214, sauber=False):
    """stelle = Ausschnitt in PDF-Punkten (moeglichst quadratisch) auf derselben Seite, steht vergroessert in der Lupe.
    sauber=True entfernt hellgraue Tabellenlinien (nur bei Strichzeichnungen)."""
    im, d, c = basis(farbe); kopf(d, c, fach, titel); seite(im, blatt, 405, 245, 650, winkel=3); d = ImageDraw.Draw(im)
    x, y = ziel; w = 2 * r
    d.line([((x + r * .68) * S, (y + r * .68) * S), ((x + r * 1.12) * S, (y + r * 1.12) * S)], fill="#1B1B1B", width=44 * S)
    d.line([((x + r * .74) * S, (y + r * .74) * S), ((x + r * .86) * S, (y + r * .86) * S)], fill=Y, width=44 * S)
    d.ellipse([(x - r - 20) * S, (y - r - 20) * S, (x + r + 20) * S, (y + r + 20) * S], fill=Y)
    z = L.page_img(blatt[0], blatt[1], int(w * .94) * S, stelle)
    if sauber: z = z.convert("L").point(lambda v: 255 if v > 130 else v).convert("RGB")
    g = Image.new("RGB", (w * S, w * S), "white")
    g.paste(z, ((g.width - z.width) // 2, (g.height - z.height) // 2)); m = Image.new("L", g.size, 0); ImageDraw.Draw(m).ellipse([0, 0, g.width - 1, g.height - 1], fill=255)
    im.paste(g, ((x - r) * S, (y - r) * S), m); d = ImageDraw.Draw(im)
    kacheln(d, c, antworten); fuss(im, c, knopf, info); return ende(im, out)
