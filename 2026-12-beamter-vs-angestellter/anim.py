import sys, math, cv2, numpy as np, subprocess, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, os.path.join(HERE, "..", "tools")); sys.path.insert(0, HERE); os.chdir(HERE)
from mrmint_mint2 import BODY, HEAD
from PIL import Image, ImageDraw
from words import chunks, WORDS
W, H = 1080, 1350; FPS = 30
DG = (16, 72, 57); WHITE = (255, 255, 255); MINT = (44, 168, 158); INK = (18, 26, 24)
GREY = (150, 160, 157); GREYL = (226, 231, 229); RED = (200, 70, 60); PAPER = (246, 248, 247)
AA = cv2.LINE_AA
AUD = eval(open('aud.txt').read())  # Laengen der atempo-Dateien audio_f/sN.mp3 (ffprobe), Liste in Folienreihenfolge
NS = len(AUD)
A0 = 0.4; TAIL = 0.9; K = 1.08
DUR = [A0 + a / K + TAIL for a in AUD]
SLIDE_Y = 170; CAPY = 1345; SH = 1090
dark = {1, 8}
SUBS = {i: chunks(i) for i in range(1, NS + 1)}
TXT = []
def load(p): return cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2RGB)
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
def headline(bg, col, lines, y0, size, starts, lh=None, x=80):
    lh = lh or int(size * 1.2)
    for k, (s, t0) in enumerate(zip(lines, starts)):
        p = ease((TA - t0) / 0.4)
        if p > 0: TXT.append((x, y0 + k * lh + int((1 - p) * 22), s, HEAD(size), fade(col, bg, p), "la"))
def reveal(L, lines, x, y, size, col, p, bgc, lh=48, w=780):
    h = lh * len(lines) + 12
    t = Image.new("RGB", (w, h), bgc); d = ImageDraw.Draw(t)
    for k, s in enumerate(lines): d.text((0, k * lh), s, font=BODY(size, "Medium"), fill=col)
    cw = int(w * min(max(p, 0), 1))
    if cw > 0: L[y:y + h, x:x + cw] = np.array(t)[:, :cw]
def stamp(L, label, cx, cy, ang, col, p):
    if p <= 0: return L
    f = HEAD(54); tw = int(f.getlength(label)) + 60; th = 100
    t = Image.new("RGBA", (tw, th), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    d.rounded_rectangle([2, 2, tw - 3, th - 3], radius=14, outline=col + (255,), width=7)
    d.text((tw // 2, th // 2), label, font=f, fill=col + (255,), anchor="mm")
    sc = 1.0 + 0.8 * (1 - p); t = t.resize((int(tw * sc), int(th * sc)), Image.LANCZOS).rotate(ang, expand=True, resample=Image.BICUBIC)
    a = t.split()[3].point(lambda v: int(v * min(p * 2, 1)))
    im = Image.fromarray(L); im.paste(t.convert("RGB"), (int(cx - t.width / 2), int(cy - t.height / 2)), a); return np.array(im)


def person(L, cx, cy, s, col, fillc=None):
    cv2.circle(L, (cx, cy - int(s * 0.9)), int(s * 0.45), col, -1 if fillc is None else -1, AA)
    cv2.ellipse(L, (cx, cy + int(s * 0.55)), (int(s * 0.8), int(s * 0.75)), 0, 180, 360, col, -1, AA)
def sparks(L, cx, cy, r, col, n=8, p=1.0, rot=0.0):
    for k in range(n):
        a = rot + k * 2 * math.pi / n
        cv2.line(L, (int(cx + r * math.cos(a)), int(cy + r * math.sin(a))), (int(cx + (r + 26 * p) * math.cos(a)), int(cy + (r + 26 * p) * math.sin(a))), col, 6, AA)
def balance(L, cx, cy, tilt, col):
    cv2.line(L, (cx, cy), (cx, cy + 300), col, 10, AA); cv2.line(L, (cx - 90, cy + 300), (cx + 90, cy + 300), col, 10, AA)
    a = math.radians(tilt); dx, dy = 300 * math.cos(a), 300 * math.sin(a)
    l, r = (int(cx - dx), int(cy - dy)), (int(cx + dx), int(cy + dy))
    cv2.line(L, l, r, col, 10, AA)
    for (x, y), c in ((l, MINT), (r, (230, 120, 110))):
        cv2.line(L, (x, y), (x - 70, y + 140), col, 4, AA); cv2.line(L, (x, y), (x + 70, y + 140), col, 4, AA)
        cv2.ellipse(L, (x, y + 140), (80, 24), 0, 0, 180, col, -1, AA)
        cv2.circle(L, (x, y + 112), 26, c, -1, AA)
    cv2.circle(L, (cx, cy), 16, col, -1, AA)
def bubble(L, x0, y0, x1, y1, tail_x, col, line, p=1.0):
    rrect(L, x0, y0, x1, y1, 36, fill=col, line=line, th=5)
    cv2.fillPoly(L, [np.array([(tail_x, y1 - 4), (tail_x + 40, y1 - 4), (tail_x + (20 if tail_x < 540 else 20), y1 + 44)], np.int32)], col, AA)
def note(L, x0, y0, w, h, lines, col=INK, bg=PAPER, alpha=1.0, chk=None):
    rrect(L, x0, y0, x0 + w, y0 + h, 14, fill=bg, line=col, th=4)
    for k in range(lines): cv2.line(L, (x0 + 28, y0 + 40 + k * 34), (x0 + w - 28 - (k % 2) * 50, y0 + 40 + k * 34), GREYL if bg == PAPER else col, 6, AA)

PARENT = (70, 130, 160)
def heart(L, cx, cy, s, col=None):
    r = max(int(s * 0.55), 4)
    cv2.circle(L, (cx, cy), r, (252, 208, 70), -1, AA); cv2.circle(L, (cx, cy), r, (196, 140, 30), max(r // 12, 2), AA)
    for sg in (-1, 1): cv2.circle(L, (cx + sg * int(r * 0.36), cy - int(r * 0.2)), max(int(r * 0.11), 2), (90, 55, 20), -1, AA)
    cv2.ellipse(L, (cx, cy + int(r * 0.05)), (int(r * 0.55), int(r * 0.5)), 0, 20, 160, (90, 55, 20), max(r // 10, 2), AA)
    for sg in (-1, 1): cv2.circle(L, (cx + sg * int(r * 0.62), cy + int(r * 0.2)), max(int(r * 0.13), 2), (245, 150, 130), -1, AA)

GOLD = (252, 208, 70)
def sheet(L, x, y, w, h, nlines=3, col=INK, bg=PAPER, name=None, nbox=None):
    rrect(L, x, y, x + w, y + h, 12, fill=bg, line=col, th=4)
    cv2.line(L, (x + 24, y + 34), (x + int(w * 0.55), y + 34), GREY, 6, AA)
    for k in range(nlines): cv2.line(L, (x + 24, y + 78 + k * 30), (x + w - 24 - (k % 2) * 60, y + 78 + k * 30), GREYL, 6, AA)
def star(L, cx, cy, r, col):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    cv2.fillPoly(L, [np.array(pts, np.int32)], col, AA)
def T(i, w):
    for x in WORDS[i]:
        if x[0].lower().startswith(w.lower()): return x[1]
    return 0.0
PX0, PY0, PX1, PY1 = 110, 470, 970, 1120
def paper(L, x0=PX0, y0=PY0, x1=PX1, y1=PY1):
    rrect(L, x0, y0, x1, y1, 18, fill=PAPER, line=INK, th=5)
def fbox(L, x, y, w, h, kind, col=INK):
    if kind == "head":
        rrect(L, x, y, x + w, y + h, 10, fill=(214, 240, 236), line=MINT, th=4)
        cv2.line(L, (x + 20, y + h // 2), (x + w - 60, y + h // 2), MINT, 8, AA)
    elif kind == "table":
        rrect(L, x, y, x + w, y + h, 8, fill=WHITE, line=col, th=4)
        for k in range(1, 3): cv2.line(L, (x, y + k * h // 3), (x + w, y + k * h // 3), GREYL, 3, AA)
        cv2.line(L, (x + w // 2, y), (x + w // 2, y + h), GREYL, 3, AA)
    else:
        rrect(L, x, y, x + w, y + h, 8, fill=WHITE, line=col, th=4)
        cv2.circle(L, (x + w - 70, y + 70), 30, GOLD, -1, AA)
        cv2.fillPoly(L, [np.array([(x + 20, y + h - 20), (x + w // 2 - 10, y + h // 2 + 10), (x + w // 2 + 40, y + h - 20)], np.int32)], MINT, AA)
def lines(L, x, y, n, w, col=GREYL):
    for k in range(n): cv2.line(L, (x, y + k * 36), (x + w - (k % 2) * 90, y + k * 36), col, 6, AA)
def abscene(L, ax=0, ay=0, bx=0, by=0, cx=0, cy=0):
    paper(L)
    fbox(L, 180 + ax, 520 + ay, 520, 70, "head")
    fbox(L, 180 + bx, 640 + by, 360, 250, "table")
    fbox(L, 600 + cx, 640 + cy, 300, 250, "pic")
    lines(L, 180, 950, 4, 700)
def keycap(L, cx, cy, d, press):
    oy = int(8 * press)
    rrect(L, cx - 60, cy - 50 + oy + (8 - 8 * press if False else 0), cx + 60, cy + 50 + oy, 16, fill=fade(MINT, PAPER, press * 0.8) if press > 0.05 else PAPER, line=INK, th=5)
    dx, dy = {"l": (-1, 0), "u": (0, -1), "r": (1, 0), "d": (0, 1)}[d]
    col = WHITE if press > 0.5 else INK
    cv2.arrowedLine(L, (cx - dx * 24, cy + oy - dy * 24), (cx + dx * 24, cy + oy + dy * 24), col, 8, AA, tipLength=0.5)
def pulse(t0, dur=0.25):
    return ease((TA - t0) / 0.08) * (1 - ease((TA - t0 - dur) / 0.1))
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
def magnifier(L, cx, cy, r, p):
    cv2.circle(L, (cx, cy), r, WHITE, -1, AA)
    cv2.circle(L, (cx, cy), r, INK, 8, AA)
    cv2.line(L, (cx + int(r * 0.7), cy + int(r * 0.7)), (cx + int(r * 1.5), cy + int(r * 1.5)), INK, 18, AA)
def balloon(L, cx, cy, rx, ry, col, lab, size, hand):
    cv2.line(L, (cx, cy + ry), hand, GREY, 3, AA)
    cv2.ellipse(L, (cx, cy), (rx, ry), 0, 0, 360, col, -1, AA)
    cv2.fillPoly(L, [np.array([(cx - 10, cy + ry + 10), (cx + 10, cy + ry + 10), (cx, cy + ry - 4)], np.int32)], col, AA)
    cv2.ellipse(L, (cx - rx // 3, cy - ry // 3), (rx // 6, ry // 4), -30, 0, 360, tuple(min(255, c + 70) for c in col), -1, AA)
    TXT.append((cx, cy + 6, lab, BODY(size, "SemiBold"), WHITE, "mm"))
def clock(L, cx, cy, r, ang_min, ang_hour, col, th=8):
    cv2.circle(L, (cx, cy), r, col, th, AA)
    for k in range(12):
        a = math.radians(k * 30); cv2.line(L, (int(cx + (r - 22) * math.cos(a)), int(cy + (r - 22) * math.sin(a))), (int(cx + (r - 8) * math.cos(a)), int(cy + (r - 8) * math.sin(a))), col, 4, AA)
    for ang, ln, t in [(ang_hour, r * 0.5, 9), (ang_min, r * 0.78, 6)]:
        a = math.radians(ang); cv2.line(L, (cx, cy), (int(cx + ln * math.cos(a)), int(cy + ln * math.sin(a))), col, t, AA)
    cv2.circle(L, (cx, cy), 9, col, -1, AA)
def calendar(L, x0, y0, w, h, mark=0.0, ok=0.0):
    rrect(L, x0, y0, x0 + w, y0 + h, 18, fill=WHITE, line=INK, th=5)
    cv2.rectangle(L, (x0, y0), (x0 + w, y0 + 50), DG, -1, AA)
    for r in range(2):
        for c in range(5):
            cx = x0 + 50 + c * (w - 100) // 4; cy = y0 + 105 + r * 65
            cv2.circle(L, (cx, cy), 10, GREYL, -1, AA)
    cx, cy = x0 + 50 + 2 * (w - 100) // 4, y0 + 105
    if mark > 0: cv2.circle(L, (cx, cy), int(26 * mark), MINT, 6, AA)
# ================= Beamter oder angestellt: neue Szenen =================
def bez(a, c, b, t):
    u = 1 - t
    return (u * u * a[0] + 2 * u * t * c[0] + t * t * b[0], u * u * a[1] + 2 * u * t * c[1] + t * t * b[1])
def rot(cx, cy, ang, dx, dy):
    a = math.radians(ang); return (cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a))
GOLDD = (196, 140, 30)
def family(L, cx, cy, s, col, col2=None):
    col2 = col2 or col
    person(L, cx - int(s * 1.05), cy, s, col); person(L, cx + int(s * 1.05), cy, s, col); person(L, cx, cy + int(s * 0.5), int(s * 0.62), col2)
def door(L, x0, y0, w, h, hinge_left, op, fillc):
    fw = int(w * (1 - 0.2 * op)); sk = int(26 * op)
    cv2.rectangle(L, (x0 - 16, y0 - 16), (x0 + w + 16, y0 + h + 16), WHITE, 6, AA)
    cv2.rectangle(L, (x0, y0), (x0 + w, y0 + h), (8, 40, 32), -1)
    if hinge_left:
        pts = [(x0, y0), (x0 + fw, y0 + sk), (x0 + fw, y0 + h - sk), (x0, y0 + h)]; free = x0 + fw
    else:
        pts = [(x0 + w, y0), (x0 + w - fw, y0 + sk), (x0 + w - fw, y0 + h - sk), (x0 + w, y0 + h)]; free = x0 + w - fw
    P = np.array(pts, np.int32)
    cv2.fillPoly(L, [P], fillc, AA); cv2.polylines(L, [P], True, WHITE, 5, AA)
    cv2.circle(L, (free + (-30 if hinge_left else 30), y0 + h // 2 + 40), 14, GOLD, -1, AA)
    return x0 + (fw // 2 if hinge_left else w - fw // 2)
def s1(L):
    bg = DG
    headline(bg, WHITE, ["Beamter oder", "angestellt?"], 185, 88, [-1.0, -0.9], lh=106)
    tb = T(1, "Beamter"); tg = T(1, "angestellt")
    hr = ease((TA - tg) / 0.3); hl = ease((TA - tb) / 0.3) * (1 - hr)
    sw = lambda ph: 0.3 + 0.22 * math.sin(TA * 2.4 + ph)
    base = (30, 92, 76)
    cl = door(L, 120, 520, 300, 470, True, sw(0) + 0.6 * hl, fade(MINT, base, hl))
    cr = door(L, 660, 520, 300, 470, False, sw(2.0) + 0.6 * hr, fade(MINT, base, hr))
    TXT.append((cl, 640, "Beamter", BODY(40, "SemiBold"), WHITE, "mm")); TXT.append((cr, 640, "Angestellt", BODY(40, "SemiBold"), WHITE, "mm"))
    person(L, 540, 1040, 95, MINT)
    zy = 700 + int(10 * math.sin(TA * 2.0))
    rrect(L, 485, zy, 595, zy + 140, 10, fill=PAPER, line=INK, th=4)
    for k in range(3): cv2.line(L, (505, zy + 28 + k * 26), (575 - (k % 2) * 25, zy + 28 + k * 26), GREY, 5, AA)
    cv2.circle(L, (540, zy + 108), 18, GOLD, -1, AA); cv2.circle(L, (540, zy + 108), 18, GOLDD, 3, AA)
    for sx, ph in ((400, 0.0), (680, 1.7)):
        q = 0.5 + 0.5 * math.sin(TA * 3.2 + ph)
        TXT.append((sx, 705 - int(8 * q), "?", HEAD(90 + int(26 * q)), fade(GOLD, DG, 0.6 + 0.4 * q), "mm"))
    return L
def coin(L, cx, y, col=GOLD):
    cv2.ellipse(L, (cx, y + 22), (96, 22), 0, 0, 360, GOLDD, -1, AA)
    cv2.rectangle(L, (cx - 96, y), (cx + 96, y + 22), col, -1)
    cv2.line(L, (cx - 96, y), (cx - 96, y + 22), GOLDD, 3, AA); cv2.line(L, (cx + 96, y), (cx + 96, y + 22), GOLDD, 3, AA)
    cv2.ellipse(L, (cx, y + 22), (96, 22), 0, 0, 180, GOLDD, 3, AA)
    cv2.ellipse(L, (cx, y), (96, 22), 0, 0, 360, col, -1, AA); cv2.ellipse(L, (cx, y), (96, 22), 0, 0, 360, GOLDD, 3, AA)
    cv2.ellipse(L, (cx, y), (52, 11), 0, 0, 360, GOLDD, 3, AA)
def coinstack(L, cx, base, n, t0, step=0.11, first=0, col=GOLD, drop=240):
    for k in range(first, n):
        p = ease((TA - t0 - step * (k - first)) / 0.22)
        if p > 0: coin(L, cx, base - k * 22 - int((1 - p) * drop), col)
def s2(L):
    bg = WHITE
    tb = T(2, "Baden"); pp = ease((TA - tb + 0.1) / 0.3)
    if pp > 0:
        rrect(L, 270, 200 - int((1 - pp) * 30), 810, 290 - int((1 - pp) * 30), 45, fill=DG)
        TXT.append((540, 245 - int((1 - pp) * 30), "Baden-Württemberg", HEAD(46), fade(WHITE, DG, pp), "mm"))
    ta_ = T(2, "Angestellte")
    coinstack(L, 300, 1000, 12, ta_ - 0.2, 0.12); coinstack(L, 700, 1000, 8, ta_ - 0.2, 0.12)
    TXT.append((300, 1085, "Beamter", BODY(36, "SemiBold"), fade(INK, WHITE, ease((TA - ta_) / 0.3)), "mm"))
    TXT.append((700, 1085, "Angestellt", BODY(36, "SemiBold"), fade(INK, WHITE, ease((TA - ta_) / 0.3)), "mm"))
    tw = T(2, "weniger"); pa = ease((TA - tw) / 0.4)
    if pa > 0:
        y0, y1 = 1000 - 11 * 22 - 22, 1000 - 7 * 22 - 22
        for x in range(410, int(410 + 420 * pa), 36): cv2.line(L, (x, y0), (min(x + 20, 830), y0), RED, 5, AA)
        e = int(y0 + (y1 - y0) * pa)
        cv2.arrowedLine(L, (830, y0), (830, e), RED, 6, AA, tipLength=0.2)
        if pa > 0.9:
            TXT.append((915, (y0 + y1) // 2, "netto", BODY(28, "SemiBold"), RED, "mm"))
    tf = T(2, "Familienzuschlag"); pf = ease((TA - tf + 0.2) / 0.4)
    if pf > 0:
        family(L, 300, 500, int(46 * pf), MINT, GOLD)
    coinstack(L, 300, 1000, 14, tf + 0.5, 0.35, first=12, col=(255, 228, 120), drop=230)
    td = T(2, "Den"); pg = ease((TA - td) / 0.4)
    if pg > 0: family(L, 700, 500, 46, fade(GREY, WHITE, pg), fade(GREY, WHITE, pg))
    tn = T(2, "nur"); px = ease((TA - tn) / 0.35)
    if px > 0:
        cv2.line(L, (640, 440), (640 + int(120 * px), 440 + int(120 * px)), RED, 12, AA)
        if px > 0.99: cv2.line(L, (760, 440), (640, 560), RED, 12, AA)
    return L
def sickface(L, cx, cy, r):
    cv2.circle(L, (cx, cy), r, (222, 232, 170), -1, AA); cv2.circle(L, (cx, cy), r, (140, 150, 90), 5, AA)
    for sg in (-1, 1):
        cv2.circle(L, (cx + sg * int(r * 0.38), cy - int(r * 0.12)), int(r * 0.09), (90, 55, 20), -1, AA)
        cv2.line(L, (cx + sg * int(r * 0.6), cy - int(r * 0.4 + (0 if sg < 0 else 0))), (cx + sg * int(r * 0.2), cy - int(r * (0.3 if sg < 0 else 0.5))), (90, 55, 20), 5, AA)
    cv2.ellipse(L, (cx, cy + int(r * 0.62)), (int(r * 0.34), int(r * 0.18)), 0, 200, 340, (90, 55, 20), 5, AA)
    a, b = (cx + int(r * 0.15), cy + int(r * 0.5)), (cx + int(r * 1.0), cy + int(r * 0.12))
    cv2.line(L, a, b, WHITE, 14, AA); cv2.line(L, a, b, INK, 3, AA); cv2.circle(L, a, 10, RED, -1, AA)
DAYS = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So", "Mo"]
def dbox(L, c, y, fillc):
    x = 110 + c * 108
    rrect(L, x, y, x + 100, y + 100, 14, fill=fillc, line=INK, th=4)
    return x + 50, y + 50
def attest(L, cx, cy, p):
    if p <= 0: return
    k = 0.5 + 0.5 * ease(p)
    w, h = int(30 * k), int(40 * k)
    rrect(L, cx - w, cy - h, cx + w, cy + h, 6, fill=WHITE, line=RED, th=4)
    cv2.line(L, (cx - int(14 * k), cy), (cx + int(14 * k), cy), RED, 7, AA); cv2.line(L, (cx, cy - int(14 * k)), (cx, cy + int(14 * k)), RED, 7, AA)
def s3(L):
    bg = WHITE
    sickface(L, 540 + int(4 * math.sin(TA * 5)), 310, 80)
    for c, d in enumerate(DAYS): TXT.append((110 + c * 108 + 50, 478, d, BODY(28, "SemiBold"), GREY, "mm"))
    TXT.append((110, 538, "Beamter", BODY(34, "SemiBold"), INK, "lm"))
    t_a = T(3, "Beamter") + 0.3
    for c in range(8):
        wk = c in (5, 6)
        if wk: cx, cy = dbox(L, c, 560, (214, 220, 218))
        else:
            n = ease((TA - t_a - 0.3 * c) / 0.2) if c < 5 else 0
            cx, cy = dbox(L, c, 560, fade((214, 240, 236), WHITE, n))
            if n > 0.05: TXT.append((cx, cy, str(c + 1), HEAD(52), fade(DG, (214, 240, 236), n), "mm"))
    tz = T(3, "Arbeitstagen"); pz = ease((TA - tz) / 0.3)
    if pz > 0: TXT.append((754, 690, "zählt nicht", BODY(28, "SemiBold"), fade(GREY, WHITE, pz), "mm"))
    pa = ease((TA - 4.2) / 0.3); attest(L, 110 + 7 * 108 + 50, 610, pa)
    if pa > 0: TXT.append((916, 690, "Attest", BODY(28, "SemiBold"), fade(RED, WHITE, pa), "mm"))
    tg = T(3, "Angestellter"); pl = ease((TA - tg + 0.2) / 0.3)
    TXT.append((110, 770, "Angestellt", BODY(34, "SemiBold"), fade(INK, WHITE, pl), "lm"))
    ts = [5.4, 5.9, 6.5]
    for c in range(8):
        n = ease((TA - ts[c] ) / 0.2) if c < 3 else 0
        cx, cy = dbox(L, c, 800, fade((214, 240, 236), WHITE, n))
        if n > 0.05: TXT.append((cx, cy, str(c + 1), HEAD(52), fade(DG, (214, 240, 236), n), "mm"))
    tk = T(3, "Kalendertage"); pk = ease((TA - tk - 0.1) / 0.3); attest(L, 110 + 3 * 108 + 50, 850, pk)
    if pk > 0: TXT.append((484, 930, "Attest", BODY(28, "SemiBold"), fade(RED, WHITE, pk), "mm"))
    return L
def school(L, cx, cy, s=1.0):
    w, h = int(48 * s), int(32 * s)
    cv2.fillPoly(L, [np.array([(cx - w - 10, cy - h), (cx, cy - h - int(46 * s)), (cx + w + 10, cy - h)], np.int32)], DG, AA)
    rrect(L, cx - w, cy - h, cx + w, cy + h, 6, fill=PAPER, line=INK, th=4)
    rrect(L, cx - 10, cy, cx + 10, cy + h, 3, fill=MINT)
    cv2.line(L, (cx, cy - h - int(46 * s)), (cx, cy - h - int(74 * s)), INK, 4, AA)
    cv2.fillPoly(L, [np.array([(cx, cy - h - int(74 * s)), (cx + 26, cy - h - int(66 * s)), (cx, cy - h - int(58 * s))], np.int32)], RED, AA)
def s4(L):
    bg = WHITE
    mp = np.array([(170, 330), (300, 250), (520, 230), (700, 260), (860, 330), (900, 470), (850, 600), (700, 640), (520, 620), (330, 640), (200, 560), (150, 440)], np.int32)
    cv2.fillPoly(L, [mp], (232, 244, 240), AA); cv2.polylines(L, [mp], True, MINT, 5, AA)
    A, B, C = (260, 540), (560, 360), (790, 540)
    cA, cB = (400, 330), (700, 300)
    p1 = ease((TA - 0.25) / 0.8); p2 = ease((TA - 1.45) / 0.8)
    for k in range(int(30 * p1)):
        if k % 2 == 0 or True:
            a = bez(A, cA, B, k / 30); b = bez(A, cA, B, (k + 1) / 30); cv2.line(L, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), DG, 6, AA)
    for k in range(int(30 * p2)):
        if k % 3 != 2:
            a = bez(B, cB, C, k / 30); b = bez(B, cB, C, (k + 1) / 30); cv2.line(L, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), MINT, 6, AA)
    for P in (A, B, C): school(L, P[0], P[1])
    if p2 > 0: pos = bez(B, cB, C, p2)
    else: pos = bez(A, cA, B, p1)
    lift = 0 if (0 < p1 < 1 or 0 < p2 < 1) else int(6 * math.exp(-1) * 0)
    person(L, int(pos[0]), int(pos[1]) - 105 - int(30 * math.sin(math.pi * (p1 if p2 <= 0 else p2))), 30, DG if p2 <= 0 else DG)
    tb = ease((TA - T(4, "beide")) / 0.35)
    if tb > 0:
        person(L, C[0] + 60, C[1] - 105, int(30 * tb), MINT)
        check(L, C[0] + 28, C[1] - 190, 34, MINT, 10, ease((TA - T(4, "beide") - 0.2) / 0.35))
    tw = T(4, "Wer"); pl = ease((TA - tw) / 0.4)
    if pl > 0:
        oy = int((1 - pl) * 60)
        rrect(L, 130, 730 + oy, 560, 1090 + oy, 16, fill=PAPER, line=INK, th=5)
        cv2.line(L, (170, 790 + oy), (380, 790 + oy), GREY, 8, AA)
        for k in range(3): cv2.line(L, (170, 840 + k * 40 + oy), (520 - (k % 2) * 80, 840 + k * 40 + oy), GREYL, 6, AA)
        tk = T(4, "kündigt"); ps = min(max((TA - tk) / 0.5, 0), 1)
        sig = [(180 + i * 6, 1045 + int(14 * math.sin(i * 0.5)) + oy) for i in range(int(40 * ps))]
        if len(sig) > 1: cv2.polylines(L, [np.array(sig, np.int32)], False, INK, 5, AA)
        L = stamp(L, "Kündigung", 345, 965 + oy, -8, MINT, ease((TA - tk - 0.5) / 0.3))
        cx, cy = 810, 910 + oy
        tf = T(4, "Frist"); sp = max(TA - tf + 0.3, 0)
        clock(L, cx, cy, 130, -90 + sp * 200, -90 + sp * 200 / 12, INK, 8)
        TXT.append((cx, cy + 185, "Frist", BODY(38, "SemiBold"), fade(INK, WHITE, ease((TA - tf + 0.3) / 0.3)), "mm"))
    return L
def placard(L, bx, by, ang, fillc, linec, mode, ln=330):
    a = math.radians(ang); ux, uy = math.sin(a), -math.cos(a); rx, ry = math.cos(a), math.sin(a)
    tx, ty = bx + ln * ux, by + ln * uy
    cv2.line(L, (bx, by), (int(tx), int(ty)), (120, 90, 60), 12, AA)
    cxm, cym = tx + 80 * ux, ty + 80 * uy
    def pt(sx, sy): return (int(cxm + sx * 130 * rx + sy * 90 * ux), int(cym + sx * 130 * ry + sy * 90 * uy))
    P = np.array([pt(-1, -1), pt(1, -1), pt(1, 1), pt(-1, 1)], np.int32)
    cv2.fillPoly(L, [P], fillc, AA); cv2.polylines(L, [P], True, INK, 6, AA)
    if mode == "lines":
        for s_ in (0.45, -0.1): cv2.line(L, pt(-0.7, s_), pt(0.7, s_), linec, 14, AA)
        cv2.line(L, pt(-0.7, -0.65), pt(0.2, -0.65), linec, 14, AA)
    return pt
def s5(L):
    bg = WHITE
    act = ease((TA - 1.2) / 0.3)
    ang = 10 * math.sin(TA * 7) * act
    person(L, 300, 980, 130, MINT); placard(L, 395, 990, ang, WHITE, MINT, "lines", 400)
    person(L, 780, 980, 130, DG); pt = placard(L, 875, 990, 0, WHITE, DG, "blank", 400)
    TXT.append((300, 1105, "Angestellte", BODY(34, "SemiBold"), fade(GREY, WHITE, ease((TA - 0.0 + 0.2) / 0.3)), "mm"))
    tb = T(5, "Beamte"); TXT.append((780, 1105, "Beamte", BODY(34, "SemiBold"), fade(GREY, WHITE, ease((TA - tb + 0.2) / 0.3)), "mm"))
    tn = T(5, "nicht"); px = ease((TA - tn) / 0.3)
    if px > 0:
        a, b, c, d = pt(-0.8, -0.8), pt(0.8, 0.8), pt(0.8, -0.8), pt(-0.8, 0.8)
        cv2.line(L, a, (int(a[0] + (b[0] - a[0]) * px), int(a[1] + (b[1] - a[1]) * px)), RED, 14, AA)
        if px > 0.99: cv2.line(L, c, d, RED, 14, AA)
    return L
def lock(L, cx, cy, p):
    lift = int(60 * (1 - p))
    cv2.ellipse(L, (cx, cy - 10 - lift), (62, 78), 0, 180, 360, INK, 24, AA)
    cv2.line(L, (cx - 62, cy - 10 - lift), (cx - 62, cy + 6), INK, 24, AA); cv2.line(L, (cx + 62, cy - 10 - lift), (cx + 62, cy + 6 - lift), INK, 24, AA)
    rrect(L, cx - 100, cy - 10, cx + 100, cy + 190, 24, fill=DG, line=INK, th=5)
    cv2.circle(L, (cx, cy + 70), 18, WHITE, -1, AA)
    cv2.fillPoly(L, [np.array([(cx - 9, cy + 76), (cx + 9, cy + 76), (cx + 14, cy + 130), (cx - 14, cy + 130)], np.int32)], WHITE, AA)
def shield(L, cx, cy, col, p=1.0):
    s = 0.4 + 0.6 * p
    pts = [(cx - 110 * s, cy - 120 * s), (cx, cy - 150 * s), (cx + 110 * s, cy - 120 * s), (cx + 110 * s, cy + 10 * s)]
    for k in range(1, 9): pts.append(bez((cx + 110 * s, cy + 10 * s), (cx + 100 * s, cy + 110 * s), (cx, cy + 150 * s), k / 8))
    for k in range(1, 9): pts.append(bez((cx, cy + 150 * s), (cx - 100 * s, cy + 110 * s), (cx - 110 * s, cy + 10 * s), k / 8))
    P = np.array(pts, np.int32); cv2.fillPoly(L, [P], col, AA); cv2.polylines(L, [P], True, INK, 6, AA)
    w = int(24 * s); h = int(70 * s)
    cv2.rectangle(L, (cx - w, cy - h), (cx + w, cy + h), WHITE, -1, AA); cv2.rectangle(L, (cx - h, cy - w), (cx + h, cy + w), WHITE, -1, AA)
def s6(L):
    bg = WHITE
    tb = T(6, "Beamte"); pb = ease((TA - tb) / 0.4)
    if pb > 0: person(L, 540, 360, int(80 * pb), DG)
    tl = T(6, "Lebenszeit"); pl = ease((TA - tl + 0.2) / 0.4)
    tu = T(6, "unkündbar"); pc = ease((TA - tu) / 0.3)
    if pl > 0:
        cv2.arrowedLine(L, (480, 410), (350, 520), GREY, 5, AA, tipLength=0.12)
        lock(L, 300, 570 + int((1 - pl) * 30), pc)
        rrect(L, 160, 795, 440, 855, 14, fill=GOLD, line=GOLDD, th=4)
        TXT.append((300, 826, "auf Lebenszeit", BODY(31, "SemiBold"), INK, "mm"))
        if 0 < pc and TA - tu < 0.7: sparks(L, 300, 500, 110, GOLD, 10, ease((TA - tu) / 0.3), TA * 2)
    th = T(6, "Beihilfe"); ph = ease((TA - th + 0.2) / 0.4)
    if ph > 0:
        cv2.arrowedLine(L, (600, 410), (730, 520), GREY, 5, AA, tipLength=0.12)
        shield(L, 770, 660, MINT, ph)
    return L
def balance2(L, cx, cy, tilt, colL, colR):
    cv2.line(L, (cx, cy), (cx, cy + 300), INK, 10, AA); cv2.line(L, (cx - 90, cy + 300), (cx + 90, cy + 300), INK, 10, AA)
    a = math.radians(tilt); dx, dy = 300 * math.cos(a), 300 * math.sin(a)
    l, r = (int(cx - dx), int(cy - dy)), (int(cx + dx), int(cy + dy))
    cv2.line(L, l, r, INK, 10, AA)
    for (x, y), c in ((l, colL), (r, colR)):
        cv2.line(L, (x, y), (x - 70, y + 140), INK, 4, AA); cv2.line(L, (x, y), (x + 70, y + 140), INK, 4, AA)
        cv2.ellipse(L, (x, y + 140), (80, 24), 0, 0, 180, INK, -1, AA)
        cv2.circle(L, (x, y + 112), 26, c, -1, AA)
    cv2.circle(L, (cx, cy), 16, INK, -1, AA)
def house(L, cx, cy, s, col):
    cv2.fillPoly(L, [np.array([(cx - 1.2 * s, cy - 0.2 * s), (cx, cy - 1.2 * s), (cx + 1.2 * s, cy - 0.2 * s)], np.int32)], col, AA)
    cv2.rectangle(L, (int(cx - s), int(cy - 0.2 * s)), (int(cx + s), int(cy + s)), col, -1, AA)
    cv2.rectangle(L, (int(cx - 0.25 * s), int(cy + 0.3 * s)), (int(cx + 0.25 * s), int(cy + s)), WHITE, -1, AA)
def s7(L):
    bg = WHITE
    tilt = 18 * math.sin(TA * 2.8) * math.exp(-max(TA - 0.8, 0) * 1.3)
    balance2(L, 540, 470, tilt, MINT, DG)
    TXT.append((240, 830, "Beamter", BODY(34, "SemiBold"), GREY, "mm")); TXT.append((840, 830, "Angestellt", BODY(34, "SemiBold"), GREY, "mm"))
    tn = T(7, "nicht")
    if 0 < TA - tn < 0.8: sparks(L, 540, 470, 40 + 60 * ease((TA - tn) / 0.4), fade(GOLD, WHITE, 1 - (TA - tn) / 0.8), 10, 1.0, TA)
    te = T(7, "Entscheidend"); pb = ease((TA - te) / 0.4)
    if pb > 0:
        person(L, 140, 1060, 70, MINT)
        rrect(L, 250, 920 + int((1 - pb) * 30), 960, 1095 + int((1 - pb) * 30), 36, fill=PAPER, line=INK, th=5)
        th_ = ease((TA - te - 0.5) / 0.3)
        if th_ > 0: house(L, 400, 1010, int(70 * th_), DG)
        tl = T(7, "Lebenssituation"); pf = ease((TA - tl + 0.4) / 0.3)
        if pf > 0: family(L, 680, 1015, int(40 * pf), MINT, GOLD)
        pc = ease((TA - tl - 0.3) / 0.3)
        if pc > 0: heart(L, 870, 1010, int(70 * pc))
    return L
def cursor(L, x, y):
    P = np.array([(x, y), (x, y + 62), (x + 17, y + 47), (x + 44, y + 47)], np.int32)
    cv2.fillPoly(L, [P], WHITE, AA); cv2.polylines(L, [P], True, INK, 4, AA)
def s8(L):
    bg = DG
    t1 = T(8, "angestellt")
    hl = ease((TA + 0.1) / 0.2) * (1 - ease((TA - t1 + 0.15) / 0.2)); hr = ease((TA - t1 + 0.1) / 0.2)
    for x0, lab, hv, kind in [(100, "Beamter", hl, 0), (580, "Angestellt", hr, 1)]:
        oy = -int(10 * hv)
        rrect(L, x0, 300 + oy, x0 + 400, 690 + oy, 30, fill=WHITE, line=fade(MINT, (200, 205, 203), hv), th=8)
        cx = x0 + 200
        rrect(L, cx - 85, 350 + oy, cx + 85, 540 + oy, 10, fill=PAPER, line=INK, th=4)
        if kind == 0:
            for k in range(3): cv2.line(L, (cx - 55, 385 + k * 24 + oy), (cx + 55 - (k % 2) * 30, 385 + k * 24 + oy), GREYL, 6, AA)
            cv2.circle(L, (cx, 500 + oy), 24, GOLD, -1, AA); cv2.circle(L, (cx, 500 + oy), 24, GOLDD, 3, AA)
        else:
            for k in range(3): cv2.line(L, (cx - 55, 385 + k * 24 + oy), (cx + 55 - (k % 2) * 30, 385 + k * 24 + oy), GREYL, 6, AA)
            sg = [(cx - 55 + i * 4, 505 + int(10 * math.sin(i * 0.6)) + oy) for i in range(28)]
            cv2.polylines(L, [np.array(sg, np.int32)], False, MINT, 5, AA)
        TXT.append((cx, 610 + oy, lab, HEAD(50), DG, "mm"))
    kf = [(-1.0, 850, 960), (0.0, 850, 960), (0.45, 300, 540), (t1 - 0.1, 300, 540), (t1 + 0.5, 780, 540), (2.3, 780, 540), (2.9, 640, 780), (3.8, 640, 780), (4.4, 900, 1000)]
    mx, my = kf[-1][1:]
    for (a0, ax, ay), (b0, bx, by) in zip(kf, kf[1:]):
        if a0 <= TA < b0:
            e = ease((TA - a0) / (b0 - a0)); mx, my = lerp(ax, bx, e), lerp(ay, by, e); break
    cursor(L, int(mx), int(my))
    pe = ease((TA - T(8, "wählen") + 0.15) / 0.4)
    if pe > 0: heart(L, 540, 830, int(130 * pe * (1 + 0.05 * math.sin(TA * 5))))
    p = ease((TA - T(8, "Schreib") + 0.2) / 0.5)
    if p > 0:
        oy = int((1 - p) * 40); col = fade(WHITE, bg, p)
        rrect(L, 140, 945 + oy, 940, 1095 + oy, 44, fill=None, line=col, th=6)
        cv2.fillPoly(L, [np.array([(500, 947 + oy), (580, 947 + oy), (540, 905 + oy)], np.int32)], bg, AA)
        cv2.polylines(L, [np.array([(500, 945 + oy), (540, 905 + oy), (580, 945 + oy)], np.int32)], False, col, 6, AA)
        for k in range(3):
            a = 0.35 + 0.65 * (math.sin(TA * 5 - k * 0.9) * 0.5 + 0.5)
            cv2.circle(L, (440 + k * 100, 1020 + oy), 20, fade(MINT, bg, a * p), -1, AA)
    return L

SCENES = {1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8}
PATH = {3: [(0.3, 1.0, 540, 675), (1.3, 1.2, 540, 720), (7.6, 1.2, 540, 720), (8.5, 1.0, 540, 675)],
        6: [(3.4, 1.0, 540, 675), (4.3, 1.25, 600, 700), (5.7, 1.25, 600, 700), (6.4, 1.0, 540, 675)]}

def eio3(t): t = min(max(t, 0), 1); return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2
def eio5(t): t = min(max(t, 0), 1); return 16 * t ** 5 if t < 0.5 else 1 - (-2 * t + 2) ** 5 / 2
def cam(i, ta):
    kf = PATH[i]
    if ta <= kf[0][0]: return kf[0][1:]
    for n, (a, b) in enumerate(zip(kf, kf[1:])):
        if a[0] <= ta < b[0]:
            e = (eio5 if n == 0 else eio3)((ta - a[0]) / (b[0] - a[0]))
            sc = math.exp(lerp(math.log(a[1]), math.log(b[1]), e))
            return (sc, lerp(a[2], b[2], e), lerp(a[3], b[3], e))
    return kf[-1][1:]
def warp(L, s, fx, fy):
    if s <= 1.001: return L
    w, h = W / s, H / s; x0 = min(max(fx - w / 2, 0), W - w); y0 = min(max(fy - h / 2, 0), H - h)
    M = np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]])
    return cv2.warpAffine(L, M, (W, H), flags=cv2.INTER_CUBIC)
def zoom(L, i, ta):
    if i not in PATH: return L
    c0 = cam(i, ta); c1 = cam(i, ta - 0.04); c2 = cam(i, ta + 0.04)
    speed = abs(math.log(c2[0]) - math.log(c1[0])) / 0.08
    if speed < 1.2: return warp(L, *c0)
    acc = np.zeros(L.shape, np.float32); n = 11
    for k in range(n):
        t = ta - 0.022 + 0.044 * k / (n - 1); acc += warp(L, *cam(i, t)).astype(np.float32)
    return (acc / n).astype(np.uint8)
def caption(canvas, i, ta):
    cur = None
    for s, e, ws in SUBS[i]:
        if s <= ta < e: cur = ws
    if not cur: return canvas
    f = HEAD(62); im = Image.fromarray(canvas); d = ImageDraw.Draw(im, "RGBA")
    spaces = d.textlength(" ", font=f); widths = [d.textlength(w, font=f) for w in cur]
    tw_ = sum(widths) + spaces * (len(cur) - 1)
    key = max(range(len(cur)), key=lambda k: len(cur[k])) if max(len(w) for w in cur) >= 7 else -1
    x = 540 - tw_ / 2
    d.rounded_rectangle([x - 34, CAPY - 62, x + tw_ + 34, CAPY + 62], radius=34, fill=(8, 40, 32, 225))
    for k, w in enumerate(cur):
        d.text((x, CAPY), w, font=f, fill=MINT if k == key else (255, 255, 255), anchor="lm"); x += widths[k] + spaces
    return np.array(im)

BLANK = {}
def blank_for(i):
    if i in BLANK: return BLANK[i]
    full = load(f"chrome/c_{i}.png"); bg = DG if i in dark else WHITE
    b = np.empty_like(full); b[:] = bg
    b[:130] = full[:130]; b[H - 215:, :400] = full[H - 215:, :400]; b[H - 110:, W - 400:] = full[H - 110:, W - 400:]
    BLANK[i] = b; return b
def frame(i, ta):
    global TA
    TA = ta; TXT.clear()
    L = SCENES[i](blank_for(i).copy())
    L = text(L, TXT) if TXT else L
    L = zoom(L, i, ta)
    sc = SH / H; tw = int(W * sc); bg = DG if i in dark else WHITE
    small = cv2.resize(L, (tw, SH), interpolation=cv2.INTER_AREA)
    canvas = np.empty((1920, 1080, 3), np.uint8); canvas[:] = bg
    x = (1080 - tw) // 2; canvas[SLIDE_Y:SLIDE_Y + SH, x:x + tw] = small
    return caption(canvas, i, ta)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        os.makedirs("stills", exist_ok=True)
        pts = {2: [6.2], 4: [5.9], 5: [2.6], 6: [4.6]}
        for i, tl in pts.items():
            for t in tl: cv2.imwrite(f"stills/s{i}_{t}.png", cv2.cvtColor(frame(i, t), cv2.COLOR_RGB2BGR))
    else:
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS),
            "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "stumm.mp4"], stdin=subprocess.PIPE)
        for i in range(1, NS + 1):
            for f in range(int(FPS * DUR[i - 1])):
                proc.stdin.write(frame(i, (f / FPS - A0) * K).tobytes())
        proc.stdin.close(); proc.wait(); print("fertig", sum(DUR))
