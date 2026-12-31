# Zeichen-Baukasten fuer Stimm-Videos im Geschichten-Stil (seit 31.12.2026). Ein neues Video braucht nur film.py, audio_neu/ und STATUS.md.
# from basis import *  (Beispiel: 2026-12-lehrprobe-sinnvoll/film.py)
import sys, os, math, json, cv2, numpy as np
from PIL import Image, ImageDraw
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HIER, ".."), HIER]
from mrmint_mint2 import BODY, HEAD
import umbau
from umbau import blase
DG = (16, 72, 57); WHITE = (255, 255, 255); MINT = (44, 168, 158); INK = (18, 26, 24); GREY = (150, 160, 157); GREYL = (226, 231, 229); RED = (200, 70, 60); PAPER = (246, 248, 247)
GOLD = (252, 208, 70); GOLDD = (196, 140, 30); PARENT = (70, 130, 160); HELLGOLD = (255, 236, 175); HOLZ = (150, 110, 70); TINT = (214, 240, 236)
WAND = (222, 240, 235); BODENH = (193, 224, 215); BODEND = (30, 94, 77); LEUTE = (PARENT, (230, 190, 90), (120, 175, 165), (205, 130, 95), (150, 140, 190))
AA = cv2.LINE_AA; TXT = []; WORDS = {}; SCENES = {}
_z = sys.modules[__name__]; TA = 0.0
def zeit(): return _z.TA
def T(i, w, n=1):
    """Startzeit des n-ten Wortes auf Folie i, das mit w beginnt"""
    k = 0
    for x in WORDS[i]:
        if x[0].lower().startswith(w.lower()):
            k += 1
            if k == n: return x[1]
    raise KeyError((i, w))
def an(t0, d=0.3): return 1.0 if t0 <= 0 else ease((_z.TA - t0) / d)
def ease(t): t = min(max(t, 0), 1); return 1 - (1 - t) ** 3
def lerp(a, b, t): return a + (b - a) * t
def fade(col, bg, p): return tuple(int(bg[i] + (col[i] - bg[i]) * p) for i in range(3))
def text(L, items):
    im = Image.fromarray(L); d = ImageDraw.Draw(im)
    for (x, y, s, font, col, anchor) in items: d.text((x, y), s, font=font, fill=col, anchor=anchor)
    return np.array(im)
def rpts(x0, y0, x1, y1, r, n=8):
    pts = []
    for cx, cy, a0 in [(x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)]:
        for k in range(n + 1):
            a = math.radians(a0 + 90 * k / n); pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return np.array(pts, np.int32)
def rrect(L, x0, y0, x1, y1, r, fill=None, line=None, th=3):
    p = rpts(x0, y0, x1, y1, r)
    if fill is not None: cv2.fillPoly(L, [p], fill, AA)
    if line is not None: cv2.polylines(L, [p], True, line, th, AA)
def check(L, cx, cy, s, col, th, p=1.0):
    pts = [(cx - 0.5 * s, cy), (cx - 0.15 * s, cy + 0.4 * s), (cx + 0.55 * s, cy - 0.45 * s)]
    segs = [(pts[0], pts[1]), (pts[1], pts[2])]; ln = [math.dist(*sg) for sg in segs]; tot = sum(ln) * p; acc = 0
    for (a, b), l in zip(segs, ln):
        f = min(max((tot - acc) / l, 0), 1); acc += l
        if f > 0: cv2.line(L, (int(a[0]), int(a[1])), (int(a[0] + (b[0] - a[0]) * f), int(a[1] + (b[1] - a[1]) * f)), col, th, AA)
def person(L, cx, cy, s, col, fillc=None):
    cv2.circle(L, (cx, cy - int(s * 0.9)), int(s * 0.45), col, -1 if fillc is None else -1, AA)
    cv2.ellipse(L, (cx, cy + int(s * 0.55)), (int(s * 0.8), int(s * 0.75)), 0, 180, 360, col, -1, AA)
def face(L, cx, cy, r, tired, col=INK):
    for sg in (-1, 1):
        ex, ey = cx + sg * int(r * 0.38), cy - int(r * 0.08)
        if not tired:
            cv2.circle(L, (ex, ey), max(int(r * 0.11), 2), col, -1, AA)
        else:
            cv2.ellipse(L, (ex, ey), (int(r * 0.17), int(r * 0.12)), 0, 0, 180, col, -1, AA)
            cv2.line(L, (ex - int(r * 0.2), ey - 1), (ex + int(r * 0.2), ey - 1), col, max(int(r * 0.07), 3), AA)
            cv2.ellipse(L, (ex, ey + int(r * 0.17)), (int(r * 0.17), int(r * 0.07)), 0, 20, 160, fade(col, (120, 150, 150), 0.5), 3, AA)
    if not tired:
        cv2.ellipse(L, (cx, cy + int(r * 0.2)), (int(r * 0.42), int(r * 0.3)), 0, 20, 160, col, max(int(r * 0.08), 3), AA)
    else:
        cv2.ellipse(L, (cx, cy + int(r * 0.5)), (int(r * 0.26), int(r * 0.14)), 0, 200, 340, col, max(int(r * 0.08), 3), AA)
def pface(L, cx, cy, s, col, tired, droop=0):
    person(L, cx, cy + droop, s, col)
    face(L, cx, cy + droop - int(s * 0.9), int(s * 0.45), tired)
def sparks(L, cx, cy, r, col, n=8, p=1.0, rot=0.0):
    for k in range(n):
        a = rot + k * 2 * math.pi / n
        cv2.line(L, (int(cx + r * math.cos(a)), int(cy + r * math.sin(a))), (int(cx + (r + 26 * p) * math.cos(a)), int(cy + (r + 26 * p) * math.sin(a))), col, 6, AA)
def star(L, cx, cy, r, col):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    cv2.fillPoly(L, [np.array(pts, np.int32)], col, AA)
def arrow(L, a, b, col, th=8, head=24):
    cv2.line(L, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), col, th, AA)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    pts = [b, (b[0] - head * math.cos(ang - 0.45), b[1] - head * math.sin(ang - 0.45)), (b[0] - head * math.cos(ang + 0.45), b[1] - head * math.sin(ang + 0.45))]
    cv2.fillPoly(L, [np.array(pts, np.int32)], col, AA)
def clock(L, cx, cy, r, ang_min, ang_hour, col, th=8):
    cv2.circle(L, (cx, cy), r, col, th, AA)
    for k in range(12):
        a = math.radians(k * 30); cv2.line(L, (int(cx + (r - 22) * math.cos(a)), int(cy + (r - 22) * math.sin(a))), (int(cx + (r - 8) * math.cos(a)), int(cy + (r - 8) * math.sin(a))), col, 4, AA)
    for ang, ln, t in [(ang_hour, r * 0.5, 9), (ang_min, r * 0.78, 6)]:
        a = math.radians(ang); cv2.line(L, (cx, cy), (int(cx + ln * math.cos(a)), int(cy + ln * math.sin(a))), col, t, AA)
    cv2.circle(L, (cx, cy), 9, col, -1, AA)
def cross(L, cx, cy, s, p, th=14, col=RED):
    p = min(max(p, 0), 1)
    if p <= 0: return
    a = min(p * 2, 1); b = max(p * 2 - 1, 0)
    cv2.line(L, (int(cx - s), int(cy - s)), (int(cx - s + 2 * s * a), int(cy - s + 2 * s * a)), col, th, AA)
    if b > 0: cv2.line(L, (int(cx + s), int(cy - s)), (int(cx + s - 2 * s * b), int(cy - s + 2 * s * b)), col, th, AA)
def tr(cx, cy, ang, dx, dy):
    a = math.radians(ang); return (cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a))
def rpoly(L, cx, cy, w, h, ang, fill, line=INK, th=5):
    p = np.array([tr(cx, cy, ang, dx, dy) for dx, dy in [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]], np.int32)
    if fill is not None: cv2.fillPoly(L, [p], fill, AA)
    if line is not None: cv2.polylines(L, [p], True, line, th, AA)
def mail(L, cx, cy, w, col=WHITE, line=INK, th=4):
    h = int(w * 0.7)
    rrect(L, cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2, 6, fill=col, line=line, th=th)
    cv2.polylines(L, [np.array([(cx - w // 2 + 4, cy - h // 2 + 4), (cx, cy + 2), (cx + w // 2 - 4, cy - h // 2 + 4)], np.int32)], False, line, th, AA)
def heft(L, cx, cy, w, h, ang, fill=PAPER, nl=6, tcol=None):
    rpoly(L, cx, cy, w, h, ang, fill)
    rpoly(L, *tr(cx, cy, ang, -w / 2 + 22, 0), 44, h, ang, MINT, None)
    for k in range(nl):
        y = -h / 2 + 90 + k * ((h - 150) / max(nl - 1, 1))
        a = tr(cx, cy, ang, -w / 2 + 70, y); b = tr(cx, cy, ang, w / 2 - 36 - (k % 2) * 50, y)
        cv2.line(L, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), tcol or GREYL, 6, AA)
def bell(L, cx, cy, s, col=INK):
    cv2.ellipse(L, (cx, cy), (s, s), 0, 180, 360, col, -1, AA)
    cv2.fillPoly(L, [np.array([(cx - s, cy), (cx + s, cy), (cx + int(s * 1.3), cy + int(s * 0.9)), (cx - int(s * 1.3), cy + int(s * 0.9))], np.int32)], col, AA)
    cv2.circle(L, (cx, cy + int(s * 1.15)), int(s * 0.22), col, -1, AA); cv2.circle(L, (cx, cy - s - 6), int(s * 0.14), col, -1, AA)
def hourglass(L, cx, cy, h, w, level):
    top, bot = cy - h // 2, cy + h // 2
    glass = np.array([(cx - w, top), (cx + w, top), (cx + 8, cy), (cx + w, bot), (cx - w, bot), (cx - 8, cy)], np.int32)
    cv2.fillPoly(L, [glass], (232, 244, 248), AA)
    gm = np.zeros(L.shape[:2], np.uint8)
    cv2.fillPoly(gm, [glass], 255)
    sm = np.zeros(L.shape[:2], np.uint8)
    half = h // 2
    # Sand oben: sinkt von voll nach leer
    ytop = int(top + 10 + (half - 20) * (1 - (1 - level)) * 0 + (half - 10) * level)
    cv2.rectangle(sm, (cx - w, ytop), (cx + w, cy - 2), 255, -1)
    # Sand unten: Haufen waechst, oben spitz
    hb = int((half - 12) * level)
    if hb > 2:
        cv2.fillPoly(sm, [np.array([(cx - w, bot), (cx + w, bot), (cx + 22, bot - hb), (cx - 22, bot - hb)], np.int32)], 255)
    # Strahl
    if 0.02 < level < 0.98:
        cv2.rectangle(sm, (cx - 3, cy - 2), (cx + 3, bot - hb), 255, -1)
    sand = (sm > 0) & (gm > 0)
    L[sand] = GOLD
    cv2.polylines(L, [glass], True, INK, 6, AA)
    cv2.line(L, (cx - w - 14, top - 8), (cx + w + 14, top - 8), INK, 12, AA); cv2.line(L, (cx - w - 14, bot + 8), (cx + w + 14, bot + 8), INK, 12, AA)
def lens(L, cx, cy, r):
    cv2.circle(L, (cx, cy), r, INK, 9, AA)
    cv2.line(L, (cx + int(r * 0.72), cy + int(r * 0.72)), (cx + int(r * 1.55), cy + int(r * 1.55)), INK, 20, AA)
def bez(a, c, b, t):
    u = 1 - t
    return (u * u * a[0] + 2 * u * t * c[0] + t * t * b[0], u * u * a[1] + 2 * u * t * c[1] + t * t * b[1])
def lab(x, y, s, size=48, col=INK, p=1.0, bg=WHITE, h=True, an="mm"):
    if p > 0.01: TXT.append((x, y, s, HEAD(size) if h else BODY(size, "SemiBold"), fade(col, bg, min(p, 1)), an))
def dreh(L, x, y, s, size, col, ang=0.0, p=1.0):
    """gedrehte Schrift, ang in Grad wie bei rpoly"""
    if p <= 0.02: return
    f = HEAD(size); w = int(f.getlength(s)) + 40; M = Image.new("RGBA", (w, size * 2), (0, 0, 0, 0)); ImageDraw.Draw(M).text((w // 2, size), s, font=f, fill=tuple(col) + (int(255 * min(p, 1)),), anchor="mm")
    M = M.rotate(-ang, Image.BICUBIC, expand=True); im = Image.fromarray(L); im.paste(M, (int(x) - M.width // 2, int(y) - M.height // 2), M); L[:] = np.array(im)
def fest(L):
    """Schrift jetzt schon setzen, damit das Folgende davor liegt"""
    L[:] = text(L, TXT); TXT.clear()
def tafel(L, s, size=84):
    rrect(L, 50, 160, 1030, 312, 18, fill=HOLZ, line=INK, th=5); rrect(L, 68, 178, 1012, 294, 8, fill=DG)
    while HEAD(size).getlength(s) > 890: size -= 2
    lab(540, 238, s, size, WHITE, 1, DG)
def titel(z1, z2, z3, g=(104, 92, 104), y=(205, 312, 430), gold=3):
    for k, (s, sz, yy) in enumerate(zip((z1, z2, z3), g, y), 1):
        while s and HEAD(sz).getlength(s) > 985: sz -= 2
        if s: lab(540, yy, s, sz, GOLD if k == gold else WHITE, 1, DG)
def gesicht(L, cx, cy, s, col, art="froh", blick=0):
    """art: froh, neutral, muede, sorge, oh"""
    cx, cy, s = int(cx), int(cy), int(s); person(L, cx, cy, s, col); r = int(s * 0.45); hy = cy - int(s * 0.9)
    if art != "muede" and (_z.TA + cx * 0.013) % 2.3 < 0.13:  # Blinzeln haelt ruhige Bilder lebendig
        for sg in (-1, 1): ex = cx + sg * int(r * 0.38) + int(blick * r * 0.2) * (art != "froh"); cv2.line(L, (ex - int(r * 0.14), hy - int(r * 0.06)), (ex + int(r * 0.14), hy - int(r * 0.06)), INK, max(int(r * 0.08), 3), AA)
        if art == "froh": cv2.ellipse(L, (cx, hy + int(r * 0.2)), (int(r * 0.42), int(r * 0.3)), 0, 20, 160, INK, max(int(r * 0.08), 3), AA)
        else: cv2.line(L, (cx - int(r * 0.25), hy + int(r * 0.42)), (cx + int(r * 0.25), hy + int(r * 0.42)), INK, max(int(r * 0.08), 3), AA)
        return
    if art in ("froh", "muede"): face(L, cx, hy, r, art == "muede"); return
    for sg in (-1, 1):
        ex = cx + sg * int(r * 0.38) + int(blick * r * 0.2); cv2.circle(L, (ex, hy - int(r * 0.08)), max(int(r * 0.11), 2), INK, -1, AA)
        if art == "sorge": cv2.line(L, (ex - int(r * 0.17), hy - int(r * (0.42 if sg > 0 else 0.3))), (ex + int(r * 0.17), hy - int(r * (0.3 if sg > 0 else 0.42))), INK, max(int(r * 0.07), 3), AA)
    th = max(int(r * 0.08), 3)
    if art == "oh": cv2.ellipse(L, (cx, hy + int(r * 0.45)), (int(r * 0.14), int(r * 0.18)), 0, 0, 360, INK, -1, AA)
    elif art == "sorge": cv2.ellipse(L, (cx, hy + int(r * 0.6)), (int(r * 0.28), int(r * 0.18)), 0, 200, 340, INK, th, AA)
    else: cv2.line(L, (cx - int(r * 0.3), hy + int(r * 0.42)), (cx + int(r * 0.3), hy + int(r * 0.42)), INK, th, AA)
def stift(L, x, y, a=-40, ln=190, col=GOLD):
    """Spitze bei x, y"""
    f = ln / 190; q = 20 * f
    rpoly(L, *tr(x, y, a, 110 * f, 0), ln, 40 * f, a, col, INK, 5); rpoly(L, *tr(x, y, a, 190 * f, 0), 34 * f, 40 * f, a, RED, INK, 5)
    cv2.fillPoly(L, [np.array([tr(x, y, a, 16 * f, -q), tr(x, y, a, 16 * f, q), tr(x, y, a, -20 * f, 0)], np.int32)], INK, AA)
def tisch(L, x0, x1, y, h=34):
    rrect(L, x0, y, x1, y + h, 8, fill=HOLZ, line=INK, th=5)
def blatt(L, cx, cy, w, h, ang=0, zeilen=5, fill=PAPER, line=INK):
    rpoly(L, cx, cy, w, h, ang, fill, line, 5)
    for k in range(zeilen):
        y = -h / 2 + h * (k + 1) / (zeilen + 1); a = tr(cx, cy, ang, -w * 0.38, y); b = tr(cx, cy, ang, w * (0.38 - 0.16 * (k % 2)), y)
        cv2.line(L, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), GREY, max(int(h / 40), 4), AA)
def buch(L, cx, cy, w, h, col=MINT, s=None, size=40):
    rrect(L, int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2), 14, fill=col, line=INK, th=6); cv2.line(L, (int(cx - w / 2 + w * 0.12), int(cy - h / 2 + 4)), (int(cx - w / 2 + w * 0.12), int(cy + h / 2 - 4)), INK, 5, AA)
    if s: lab(int(cx + w * 0.05), int(cy), s, size, WHITE, 1, col)
def plakette(L, cx, cy, r, p=1.0, ok=True):
    if p <= 0.02: return
    rr = int(r * p); cv2.circle(L, (cx, cy), rr, GOLD if ok else WHITE, -1, AA); cv2.circle(L, (cx, cy), rr, GOLDD if ok else RED, max(r // 8, 5), AA)
    if ok: check(L, cx - 3, cy + 2, r * 1.05, DG, max(r // 4, 8), p)
    else: cross(L, cx, cy, int(r * 0.45), p, max(r // 5, 8), RED)
def pille(L, x0, y0, x1, y1, s, size, p=1.0, fill=DG, col=WHITE):
    if p <= 0.02: return
    o = int((1 - p) * 20); rrect(L, x0, y0 + o, x1, y1 + o, min((y1 - y0) // 2, 40), fill=fill); lab((x0 + x1) // 2, (y0 + y1) // 2 + o + 2, s, size, col, p, fill)
def sprech(L, x0, y0, x1, y1, tx, zeilen, size, p=1.0, fill=WHITE, line=DG, col=DG):
    """zeilen: Liste von Texten, die Blase waechst nicht, erscheint aber mit p"""
    if p <= 0.02: return
    o = int((1 - p) * 26); blase(L, x0, y0 + o, x1, y1 + o, tx, fill, line, 7, 32)
    n = len(zeilen); lh = int(size * 1.17)
    for k, s in enumerate(zeilen): lab((x0 + x1) // 2, int((y0 + y1) / 2 + o + 2 + (k - (n - 1) / 2) * lh), s, size, col, p, fill)
def gruppen(i, ns):
    w = WORDS[i]; assert sum(ns) == len(w), (i, len(w), [x[0] for x in w]); out = []; a = 0
    for n in ns:
        b = a + n; out.append((w[a][1] - (0.05 if a == 0 else 0.02), w[b][1] - 0.02 if b < len(w) else w[-1][2] + 0.5, [x[0] for x in w[a:b]])); a = b
    return out
def lade(ordner="audio_neu"):
    d = json.load(open(ordner + "/worte.json")); umbau.K = d["tempo"]
    for k, v in d["worte"].items(): WORDS[int(k)] = [tuple(x) for x in v]
def film(szenen, kick, unter, sfx=(), dunkel=None, boden=None, farbe=None, musik=0.042, cover=0.0, **kw):
    """szenen: {folie: funktion} in Reihenfolge; erste und letzte Folie dunkel; Musik endet vor der Schlussfrage"""
    ids = list(szenen); dk = dunkel or {ids[0], ids[-1]}
    bo = {i: (1112, BODEND if i in dk else BODENH) for i in ids}; bo.update(boden or {}); bo = {k: v for k, v in bo.items() if v}
    fa = {i: WAND for i in ids if i not in dk}; fa.update(farbe or {})
    f = umbau.Film(_z, ids, kick, dk, scenes=szenen, farbe=fa, boden=bo, subs={i: gruppen(i, n) for i, n in unter.items()}, audio="audio_neu", sanft=True, endtail=0.55, musik=musik, musikdatei="musik_beat.mp3", musikende=ids[-1], sfx=sfx, **kw); f.coverzeit = cover; return f
def los(f):
    umbau.main(f)
def bilder(f, liste, out="bilder.png", spalten=5):
    """Einzelbilder pruefen: liste = [(Position ab 0, Zeit in der Aufnahme), ...]"""
    b = Image.new("RGB", (540 * spalten, 960 * math.ceil(len(liste) / spalten)))
    for k, (n, t) in enumerate(liste): b.paste(Image.fromarray(f.frame(n, t)).resize((540, 960)), (k % spalten * 540, k // spalten * 960))
    b.save(out)
KINDER = ((230, 160, 70), (150, 120, 190), (90, 150, 200), (120, 175, 165))
def wahl(L, k, links, rechts, y=640, h=212, size=72):
    """zwei Antwortkarten; links/rechts = (Text, Zeichenfunktion(L, x, y)); k = 0 oder 1 leuchtet"""
    for j, (x, (s, mal)) in enumerate(((290, links), (790, rechts))):
        on = j == k; z = 1.0 + (0.05 * abs(math.sin(_z.TA * 5)) if on else 0); w, hh = int(215 * z), int(h * z); c = GOLD if on else BODEND
        rrect(L, x - w, y - hh, x + w, y + hh, 34, fill=c, line=GOLD, th=8); mal(L, x, y - 45)
        while HEAD(size).getlength(s) > 390: size -= 2
        lab(x, y + h - 62, s, size, DG if on else WHITE, 1, c)
def karte(L, x0, y0, x1, y1, p, aktiv):
    """Karte, die erst blass ist und beim Wort lebendig wird"""
    rrect(L, x0, y0, x1, y1, 22, fill=fade(WHITE, (232, 244, 240), p), line=fade(MINT if aktiv else INK, (190, 212, 205), p), th=8 if aktiv else 6)
