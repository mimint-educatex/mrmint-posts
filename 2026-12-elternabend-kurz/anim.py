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
dark = {1, 10}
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
    fillc = (222, 242, 238) if col == WHITE else col
    ol = DG if line == INK else line
    rrect(L, x0, y0, x1, y1, 36, fill=fillc, line=ol, th=8)
    tri = np.array([(tail_x, y1 - 6), (tail_x + 44, y1 - 6), (tail_x + 20, y1 + 50)], np.int32)
    cv2.fillPoly(L, [tri], fillc, AA)
    cv2.line(L, tuple(tri[0]), tuple(tri[2]), ol, 8, AA); cv2.line(L, tuple(tri[1]), tuple(tri[2]), ol, 8, AA)
    cv2.line(L, (tail_x + 4, y1), (tail_x + 40, y1), fillc, 11, AA)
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
def school(L, cx, cy, s=1.0):
    w, h = int(48 * s), int(32 * s)
    cv2.fillPoly(L, [np.array([(cx - w - 10, cy - h), (cx, cy - h - int(46 * s)), (cx + w + 10, cy - h)], np.int32)], DG, AA)
    rrect(L, cx - w, cy - h, cx + w, cy + h, 6, fill=PAPER, line=INK, th=4)
    rrect(L, cx - 10, cy, cx + 10, cy + h, 3, fill=MINT)
    cv2.line(L, (cx, cy - h - int(46 * s)), (cx, cy - h - int(74 * s)), INK, 4, AA)
    cv2.fillPoly(L, [np.array([(cx, cy - h - int(74 * s)), (cx + 26, cy - h - int(66 * s)), (cx, cy - h - int(58 * s))], np.int32)], RED, AA)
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
def cursor(L, x, y):
    P = np.array([(x, y), (x, y + 62), (x + 17, y + 47), (x + 44, y + 47)], np.int32)
    cv2.fillPoly(L, [P], WHITE, AA); cv2.polylines(L, [P], True, INK, 4, AA)

# ================= Feierabend und Mails: Szenen =================
def mail(L, cx, cy, w, col=WHITE, line=INK, th=4):
    h = int(w * 0.7)
    rrect(L, cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2, 6, fill=col, line=line, th=th)
    cv2.polylines(L, [np.array([(cx - w // 2 + 4, cy - h // 2 + 4), (cx, cy + 2), (cx + w // 2 - 4, cy - h // 2 + 4)], np.int32)], False, line, th, AA)
def bell(L, cx, cy, s, col=INK):
    cv2.ellipse(L, (cx, cy), (s, s), 0, 180, 360, col, -1, AA)
    cv2.fillPoly(L, [np.array([(cx - s, cy), (cx + s, cy), (cx + int(s * 1.3), cy + int(s * 0.9)), (cx - int(s * 1.3), cy + int(s * 0.9))], np.int32)], col, AA)
    cv2.circle(L, (cx, cy + int(s * 1.15)), int(s * 0.22), col, -1, AA); cv2.circle(L, (cx, cy - s - 6), int(s * 0.14), col, -1, AA)
def phone(L, x0, y0, x1, y1, col=INK):
    rrect(L, x0, y0, x1, y1, 46, fill=col, line=None)
    rrect(L, x0 + 16, y0 + 40, x1 - 16, y1 - 40, 18, fill=WHITE)
def papers(L, x, y, n, w=170, col=PAPER):
    for k in range(n):
        rrect(L, x + (k % 2) * 8, y - k * 20, x + w + (k % 2) * 8, y - k * 20 + 70, 8, fill=col, line=INK, th=4)
        cv2.line(L, (x + 20, y - k * 20 + 30), (x + w - 30, y - k * 20 + 30), GREYL, 5, AA)
def battery(L, x, y, w, h, lvl):
    rrect(L, x, y, x + w, y + h, 14, fill=WHITE, line=INK, th=6); rrect(L, x + w // 3, y - 16, x + 2 * w // 3, y, 4, fill=INK)
    hh = int((h - 20) * lvl)
    if hh > 0: rrect(L, x + 10, y + h - 10 - hh, x + w - 10, y + h - 10, 8, fill=fade(RED, MINT, 1 - lvl) if lvl < 1 else MINT)

# ================= Hausaufgaben freiwillig: Szenen =================
def tr(cx, cy, ang, dx, dy):
    a = math.radians(ang); return (cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a))
def rpoly(L, cx, cy, w, h, ang, fill, line=INK, th=5):
    p = np.array([tr(cx, cy, ang, dx, dy) for dx, dy in [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]], np.int32)
    if fill is not None: cv2.fillPoly(L, [p], fill, AA)
    if line is not None: cv2.polylines(L, [p], True, line, th, AA)
def heft(L, cx, cy, w, h, ang, fill=PAPER, nl=6, tcol=None):
    rpoly(L, cx, cy, w, h, ang, fill)
    rpoly(L, *tr(cx, cy, ang, -w / 2 + 22, 0), 44, h, ang, MINT, None)
    for k in range(nl):
        y = -h / 2 + 90 + k * ((h - 150) / max(nl - 1, 1))
        a = tr(cx, cy, ang, -w / 2 + 70, y); b = tr(cx, cy, ang, w / 2 - 36 - (k % 2) * 50, y)
        cv2.line(L, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), tcol or GREYL, 6, AA)
def cross(L, cx, cy, s, p, th=14, col=RED):
    p = min(max(p, 0), 1)
    if p <= 0: return
    a = min(p * 2, 1); b = max(p * 2 - 1, 0)
    cv2.line(L, (int(cx - s), int(cy - s)), (int(cx - s + 2 * s * a), int(cy - s + 2 * s * a)), col, th, AA)
    if b > 0: cv2.line(L, (int(cx + s), int(cy - s)), (int(cx + s - 2 * s * b), int(cy - s + 2 * s * b)), col, th, AA)
def arrow(L, a, b, col, th=8, head=24):
    cv2.line(L, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), col, th, AA)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    pts = [b, (b[0] - head * math.cos(ang - 0.45), b[1] - head * math.sin(ang - 0.45)), (b[0] - head * math.cos(ang + 0.45), b[1] - head * math.sin(ang + 0.45))]
    cv2.fillPoly(L, [np.array(pts, np.int32)], col, AA)
def lens(L, cx, cy, r):
    cv2.circle(L, (cx, cy), r, INK, 9, AA)
    cv2.line(L, (cx + int(r * 0.72), cy + int(r * 0.72)), (cx + int(r * 1.55), cy + int(r * 1.55)), INK, 20, AA)
def lab(x, y, s, size=38, col=INK, p=1.0, bg=WHITE, h=False):
    if p > 0: TXT.append((x, y, s, HEAD(size) if h else BODY(size, "SemiBold"), fade(col, bg, min(p, 1)), "mm"))
def pop(t0, d=0.35): return ease((TA - t0) / d)
# ================= Elternabend kurz: Szenen =================
GOLDD = (196, 140, 30)
def bez(a, c, b, t):
    u = 1 - t
    return (u * u * a[0] + 2 * u * t * c[0] + t * t * b[0], u * u * a[1] + 2 * u * t * c[1] + t * t * b[1])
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
def bigclock(L, cx, cy, r, am, ah, col):
    cv2.circle(L, (cx, cy), r, col, 16, AA)
    for k in range(12):
        a = math.radians(k * 30); ln = 40 if k % 3 == 0 else 24; th = 12 if k % 3 == 0 else 8
        cv2.line(L, (int(cx + (r - 14 - ln) * math.cos(a)), int(cy + (r - 14 - ln) * math.sin(a))), (int(cx + (r - 16) * math.cos(a)), int(cy + (r - 16) * math.sin(a))), col, th, AA)
    for ang, ln, t in [(ah, r * 0.5, 22), (am, r * 0.78, 14)]:
        a = math.radians(ang); e = (int(cx + ln * math.cos(a)), int(cy + ln * math.sin(a)))
        cv2.line(L, (cx, cy), e, col, t, AA); cv2.circle(L, e, t // 2, col, -1, AA)
    cv2.circle(L, (cx, cy), 22, col, -1, AA)
def tag(L, cx, cy, w, h, p, bg, fillc=WHITE, line=None):
    if p <= 0: return
    oy = int((1 - p) * 30)
    rrect(L, cx - w // 2, cy - h // 2 + oy, cx + w // 2, cy + h // 2 + oy, 30, fill=fade(fillc, bg, p), line=None if line is None else fade(line, bg, p), th=6)
    return oy
def smiley(L, cx, cy, r):
    heart(L, cx, cy, r / 0.55)
def tint(c): return fade(c, WHITE, 0.2)

def s1(L):
    bg = DG
    headline(bg, WHITE, ["Elternabend"], 205, 104, [-1.0])
    cx, cy, r = 540, 710, 310
    cv2.circle(L, (cx, cy), r, WHITE, -1, AA)
    tz = T(1, "zwei"); ts = T(1, "Stunden")
    q = ease((TA - tz + 0.1) / 0.5)
    if q > 0:
        sec = np.zeros(L.shape[:2], np.uint8)
        cv2.ellipse(sec, (cx, cy), (r - 4, r - 4), 0, -90, -90 + 60 * q, 255, -1, AA)
        L[sec > 0] = (np.array(L[sec > 0]) * 0.1 + np.array(RED) * 0.9).astype(np.uint8)
    bigclock(L, cx, cy, r, -90 + TA * 170, -90 + TA * 170 / 12, DG)
    pc = (TA - ts + 0.15) / 0.4
    cross(L, cx, cy, 205, pc, 52, WHITE); cross(L, cx, cy, 205, pc, 32, RED)
    p = pop(tz - 0.1, 0.35)
    if p > 0:
        oy = tag(L, 540, 1090, 360, 130, p, bg, WHITE)
        L = text(L, [(540, 1093 + oy, "2 h", HEAD(100), fade(RED, WHITE, p), "mm")])
        ps = ease((TA - ts - 0.2) / 0.3)
        if ps > 0: cv2.line(L, (385, 1100 + oy), (int(385 + 310 * ps), 1100 + oy), RED, 14, AA)
    return L
def s2(L):
    sx0, sy0, sw, sh = 270, 255, 540, 764
    fl = int(6 * math.sin(TA * 2.2))
    y0 = sy0 + fl
    rrect(L, sx0 + 14, y0 + 16, sx0 + sw + 14, y0 + sh + 16, 14, fill=GREYL)
    rrect(L, sx0, y0, sx0 + sw, y0 + sh, 14, fill=PAPER, line=INK, th=5)
    cv2.line(L, (sx0 + 40, y0 + 52), (sx0 + 300, y0 + 52), INK, 10, AA)
    th_ = [T(2, "halte"), T(2, "Elternabend"), T(2, "kurz,")]
    for k in range(3):
        p = ease((TA - th_[k]) / 0.45)
        by = y0 + 120 + k * 210
        if p <= 0: continue
        xe = lambda x1: int(sx0 + 40 + (x1 - sx0 - 40) * p)
        cv2.line(L, (sx0 + 40, by), (xe(sx0 + 330), by), MINT, 20, AA)
        for j in range(3):
            cv2.line(L, (sx0 + 40, by + 44 + j * 38), (xe(sx0 + sw - 40 - (j % 2) * 90 - (k % 2) * 30), by + 44 + j * 38), fade(MINT, PAPER, 0.5), 12, AA)
    pk = pop(T(2, "kurz,") - 0.05, 0.3)
    if pk > 0: lab(540, 190, "kurz", 88, DG, pk, h=True)
    ti = T(2, "informativ.")
    p = pop(ti - 0.1, 0.35)
    if p > 0:
        cx, cy = 725, 925 + fl
        cv2.circle(L, (cx, cy), int(112 * p), GOLD, -1, AA); cv2.circle(L, (cx, cy), int(112 * p), GOLDD, 10, AA)
        check(L, cx - 4, cy + 4, 130, DG, 24, min(max((TA - ti + 0.05) / 0.4, 0), 1))
        sparks(L, cx, cy, 128, GOLD, 10, ease((TA - ti) / 0.5), TA * 0.6)
    return L
def _grp(L, tired, dr):
    rrect(L, 60, 330, 350, 900, 10, fill=(252, 240, 200), line=DG, th=14)
    cv2.rectangle(L, (34, 322), (376, 342), DG, -1, AA)
    pface(L, 175, 834, 120, PARENT, tired, dr)
    cv2.line(L, (245, 818 + dr), (305, 850 + dr), PARENT, 18, AA)
    rrect(L, 282, 846 + dr, 342, 892 + dr, 6, fill=(150, 110, 70), line=INK, th=4)
    cv2.ellipse(L, (312, 846 + dr), (16, 14), 0, 180, 360, INK, 5, AA)
    return L
def s3(L):
    tm = T(3, "müde"); tl = T(3, "Lust"); tz = T(3, "Stunden.")
    tired = TA >= tm
    dr = int(10 * ease((TA - tm) / 0.5))
    # Eingang + Eltern: blenden beim Zoom auf die Lehrkraft aus (keine Randfragmente)
    sc_ = cam(3, TA)[0]
    ga = min(max((1.18 - sc_) / 0.12, 0), 1)
    if ga > 0.01:
        Lg = L.copy(); Lg = _grp(Lg, tired, dr)
        L = cv2.addWeighted(L, 1 - ga, Lg, ga, 0)
    # Lehrer mit Kaffee
    pface(L, 775, 834, 120, MINT, tired, dr)
    cv2.line(L, (840, 806 + dr), (880, 794 + dr), MINT, 18, AA)
    rrect(L, 858, 764 + dr, 912, 820 + dr, 8, fill=WHITE, line=INK, th=5)
    cv2.ellipse(L, (916, 792 + dr), (14, 14), 0, -90, 90, INK, 5, AA)
    cv2.rectangle(L, (862, 768 + dr), (908, 776 + dr), (120, 80, 50), -1)
    if not tired:
        for k in range(2):
            x = 876 + k * 22
            pts = np.array([(x + 6 * math.sin(TA * 4 + k + j * 0.9), 744 + dr - j * 9) for j in range(6)], np.int32)
            cv2.polylines(L, [pts], False, GREY, 4, AA)
    # Gedankenblase: Lust auf zwei Stunden
    pb = pop(tl - 0.1, 0.35)
    if pb > 0:
        sc = 0.6 + 0.4 * pb
        bx0, by0, bx1, by1 = 640, 400, 880, 570
        cxm, cym = (bx0 + bx1) // 2, (by0 + by1) // 2
        hw, hh = int((bx1 - bx0) / 2 * sc), int((by1 - by0) / 2 * sc)
        bubble(L, cxm - hw, cym - hh, cxm + hw, cym + hh, 745, WHITE, INK)
        if pb > 0.6:
            clock(L, cxm, cym, 58, -90 + TA * 60, -90 + TA * 5, DG, 8)
            cross(L, cxm, cym, 62, (TA - tz + 0.4) / 0.35, 14)
    return L
def bw(x, y): return (195 + (x - 7.5) * 230, 215 + (49.8 - y) * 340)
BWPTS = [(8.45, 49.52), (8.62, 49.64), (8.95, 49.55), (9.30, 49.78), (9.60, 49.75), (9.85, 49.55), (10.05, 49.45), (10.35, 49.2), (10.40, 49.0),
         (10.30, 48.8), (10.45, 48.6), (10.25, 48.4), (10.15, 48.15), (10.12, 47.85), (9.95, 47.58), (9.55, 47.55), (9.2, 47.66), (8.85, 47.7),
         (8.55, 47.65), (8.2, 47.6), (7.6, 47.57), (7.55, 47.8), (7.55, 48.0), (7.78, 48.45), (8.2, 48.95), (8.4, 49.1)]
def s4(L):
    p0 = pop(-0.55, 0.5)
    ctr = (540, 600)
    P = np.array([(ctr[0] + (bw(*q)[0] - ctr[0]) * p0, ctr[1] + (bw(*q)[1] - ctr[1]) * p0) for q in BWPTS], np.int32)
    cv2.fillPoly(L, [P], (214, 240, 236), AA); cv2.polylines(L, [P], True, MINT, 9, AA)
    lab(230, 290, "BW", 100, DG, pop(T(4, "Baden-Württemberg") - 0.1, 0.35), h=True)
    pt = pop(T(4, "Klassenpflegschaft") - 0.2, 0.4)
    if pt > 0:
        rrect(L, 400, 530, 400 + int(320 * pt), 600, 14, fill=(150, 110, 70), line=INK, th=5)
    tg = T(4, "Themen")
    for k in range(12):
        row, c = divmod(k, 6)
        p = pop(tg + 0.09 * k, 0.3)
        if p <= 0: continue
        x = 431 + c * 62; y = (492 if row == 0 else 656) + int((1 - p) * 40 * (-1 if row == 0 else 1)) + int(3 * math.sin(TA * 3 + k))
        person(L, x, y, 34, fade(MINT, (214, 240, 236), p))
    te = T(4, "Einzelfälle"); pe = ease((TA - te) / 0.6)
    if pe > 0:
        cx, cy = 560, 810
        if pe < 1: cx = int(lerp(860, 560, pe))
        person(L, cx, cy + 15, 46, DG)
        pr = ease((TA - te - 0.3) / 0.4)
        cv2.ellipse(L, (cx, cy), (98, 98), 0, -90, -90 + 360 * pr, RED, 14, AA)
        ps = ease((TA - T(4, "gehören")) / 0.3)
        if ps > 0:
            d = 98 * 0.707
            cv2.line(L, (int(cx - d), int(cy - d)), (int(cx - d + 2 * d * ps), int(cy - d + 2 * d * ps)), RED, 14, AA)
    tk = T(4, "Kultusministerium"); pk = pop(tk - 0.1, 0.4)
    if pk > 0:
        school(L, 925, 290, 1.7 * pk)
    return L
def s5(L):
    lab(540, 195, "Termine", 88, DG, pop(-0.5, 0.4), h=True)
    x0, y0, w, h = 150, 270, 780, 440
    rrect(L, x0 + 10, y0 + 12, x0 + w + 10, y0 + h + 12, 18, fill=GREYL)
    rrect(L, x0, y0, x0 + w, y0 + h, 18, fill=WHITE, line=INK, th=5)
    cv2.rectangle(L, (x0 + 3, y0 + 3), (x0 + w - 3, y0 + 70), DG, -1, AA)
    for bx in (x0 + 150, x0 + w - 150):
        cv2.line(L, (bx, y0 - 14), (bx, y0 + 34), INK, 12, AA); cv2.circle(L, (bx, y0 + 34), 8, WHITE, -1, AA)
    dots = {}
    for r_ in range(3):
        for c in range(7):
            cx = x0 + 75 + c * (w - 150) // 6; cy = y0 + 140 + r_ * 100
            cv2.circle(L, (cx, cy), 19, GREYL, -1, AA); dots[(r_, c)] = (cx, cy)
    t1 = T(5, "Elternsprechstunden"); t2 = T(5, "Elternsprechtage.")
    p1 = pop(t1 - 0.3, 0.4)
    if p1 > 0:
        cx, cy = dots[(1, 2)]; cv2.circle(L, (cx, cy), int(33 * p1), MINT, 9, AA)
    p2 = pop(t2 - 0.3, 0.4); g = ease((TA - t2) / 0.35)
    if p2 > 0:
        cx, cy = dots[(2, 4)]; cv2.circle(L, (cx, cy), int(33 * p2), fade(GOLDD, MINT, g), 9, AA)
        if g > 0: cv2.circle(L, (cx, cy), 19, GOLD, -1, AA)
    if p1 > 0:
        xx = 150 + int((1 - p1) * -300)
        rrect(L, xx, 770, xx + 780, 900, 22, fill=WHITE, line=MINT, th=6)
        clock(L, xx + 85, 835, 44, 0, 300, DG, 6)
        cv2.line(L, (xx + 175, 815), (xx + 460, 815), MINT, 18, AA); cv2.line(L, (xx + 175, 855), (xx + 365, 855), GREYL, 11, AA)
        person(L, xx + 690, 860, 42, MINT)
    if p2 > 0:
        xx = 150 + int((1 - p2) * 300)
        rrect(L, xx, 940, xx + 780, 1070, 22, fill=fade(GOLD, WHITE, g), line=fade(DG, MINT, g), th=6 + int(3 * g))
        cv2.circle(L, (xx + 85, 1005), 34, GOLD if g < 0.5 else WHITE, -1, AA); cv2.circle(L, (xx + 85, 1005), 34, GOLDD, 7, AA)
        sparks(L, xx + 85, 1005, 46, GOLDD, 8, 1.0, TA)
        cv2.line(L, (xx + 175, 985), (xx + 530, 985), fade(DG, MINT, g), 18, AA); cv2.line(L, (xx + 175, 1025), (xx + 430, 1025), fade(WHITE, GREYL, g), 11, AA)
        for k in range(3): person(L, xx + 600 + k * 62, 1030, 28, fade(DG, MINT, g))
    return L
def s6(L):
    to = T(6, "Elternabend"); tp = T(6, "Eltern"); ts = T(6, "sprechen,"); tb = T(6, "bei"); th_ = T(6, "halbe"); tS = T(6, "Stunde")
    G = 876
    op = ease((TA - to) / 0.7)
    dx0, dy0, dw, dh = 240, G - 440, 160, 440
    cv2.rectangle(L, (dx0 - 16, dy0 - 16), (dx0 + dw + 16, dy0 + dh + 16), DG, 10, AA)
    cv2.rectangle(L, (dx0, dy0), (dx0 + dw, dy0 + dh), fade((255, 238, 170), (60, 60, 60), 0.4 + 0.6 * op), -1)
    fw = int(dw * (1 - 0.55 * op))
    P = np.array([(dx0, dy0), (dx0 + fw, dy0 + int(30 * op)), (dx0 + fw, dy0 + dh - int(30 * op)), (dx0, dy0 + dh)], np.int32)
    cv2.fillPoly(L, [P], MINT, AA); cv2.polylines(L, [P], True, DG, 6, AA)
    cv2.circle(L, (dx0 + fw - 20, dy0 + dh // 2 + 30), 10, GOLD, -1, AA)
    if op > 0.5: sparks(L, dx0 + dw // 2, dy0 - 40, 36, GOLD, 5, 0.6 + 0.4 * math.sin(TA * 5), 0)
    wk = ease((TA - tp) / 1.6)
    pxx = int(lerp(300, 620, wk)); teach = 810; cy_ = G - 44
    pa = pop(tp - 0.2, 0.3)
    if pa > 0: person(L, pxx, cy_ + int(4 * abs(math.sin(TA * 6)) * (1 if wk < 1 else 0)), 80, fade(PARENT, WHITE, pa))
    person(L, teach, cy_, 80, MINT)
    for (bx, c, tt) in ((pxx, PARENT, 0), (teach, MINT, 0.5)):
        pb = pop(ts - 0.05 + tt * 0.3, 0.25) * (1 - pop(tb - 0.05, 0.25))
        if pb > 0.02 and (bx != pxx or pa > 0.5):
            xs = bx - 70 if bx < 700 else bx - 20; by = G - 190
            bubble(L, xs, by - 40, xs + 130, by + 30, xs + 40, WHITE, INK)
            for j in range(2): cv2.line(L, (xs + 28, by - 14 + j * 24), (xs + 100 - j * 20, by - 14 + j * 24), fade(GREY, WHITE, pb), 8, AA)
    ph = pop(tb, 0.4)
    if ph > 0:
        lv = min(max((TA - th_) / (tS + 0.35 - th_), 0), 1)
        lv = lv * lv * (3 - 2 * lv)
        hourglass(L, 540, 490, int(360 * ph), int(100 * ph), lv)
    return L
def s7(L):
    lab(540, 195, "Austausch", 84, DG, pop(T(7, "Austausch") - 0.2, 0.4), h=True)
    ta = T(7, "Austausch"); tg = T(7, "gut")
    m = ease((TA - ta) / 1.0)
    ax0 = int(lerp(110, 230, m)); ax1 = ax0 + 290
    bx1 = int(lerp(970, 850, m)); bx0 = bx1 - 290
    y0, y1 = 290, 490
    colA, colB = (214, 240, 236), (252, 238, 190)
    for (x0, x1, c) in ((ax0, ax1, colA), (bx0, bx1, colB)):
        rrect(L, x0, y0, x1, y1, 40, fill=c, line=DG, th=8)
    for (x0, x1, c) in ((ax0, ax1, colA), (bx0, bx1, colB)):
        if m > 0.01: rrect(L, x0 + 6, y0 + 6, x1 - 6, y1 - 6, 36, fill=c)
    tails = [(ax0 + 70, colA), (bx1 - 114, colB)] if m < 0.6 else [(517, (232, 240, 215))]
    for tx, c in tails:
        tri = np.array([(tx, y1 - 6), (tx + 44, y1 - 6), (tx + 20, y1 + 50)], np.int32)
        cv2.fillPoly(L, [tri], c, AA); cv2.line(L, tuple(tri[0]), tuple(tri[2]), DG, 8, AA); cv2.line(L, tuple(tri[1]), tuple(tri[2]), DG, 8, AA)
        cv2.line(L, (tx + 4, y1 + 1), (tx + 40, y1 + 1), c, 11, AA)
    pb = 1 + 0.12 * pulse(tg - 0.05, 0.5)
    smiley(L, (ax0 + ax1) // 2 - 15, 390, int(70 * pb)); smiley(L, (bx0 + bx1) // 2 + 15, 390, int(70 * pb))
    tb = T(7, "aber")
    pw = pop(tg + 0.2, 0.5)
    if pw > 0:
        tilt = 16 * ease((TA - tb) / 0.7)
        cx, cy = 540, 750
        cv2.line(L, (cx, cy), (cx, cy + 330), INK, 14, AA); cv2.line(L, (cx - 110, cy + 330), (cx + 110, cy + 330), INK, 14, AA)
        a = math.radians(tilt); dxx, dyy = 300 * math.cos(a), 300 * math.sin(a)
        l, r = (int(cx - dxx), int(cy - dyy)), (int(cx + dxx), int(cy + dyy))
        cv2.line(L, l, r, INK, 14, AA)
        for (x, y) in (l, r):
            cv2.line(L, (x, y), (x - 80, y + 160), INK, 5, AA); cv2.line(L, (x, y), (x + 80, y + 160), INK, 5, AA)
            cv2.ellipse(L, (x, y + 160), (92, 26), 0, 0, 180, INK, -1, AA)
        x, y = l; rrect(L, x - 65, y + 62, x + 65, y + 140, 26, fill=(214, 240, 236), line=DG, th=7)
        smiley(L, x, y + 101, 28)
        x, y = r; pc = pop(tb - 0.1, 0.35)
        if pc > 0:
            rr = int(62 * pc)
            cv2.circle(L, (x, y + 98), rr, GOLD, -1, AA); cv2.circle(L, (x, y + 98), rr, RED, 11, AA)
            ln = rr * 0.7
            for ang, f in ((-90 + TA * 180, 0.85), (-90 + TA * 15, 0.55)):
                aa = math.radians(ang); cv2.line(L, (x, y + 98), (int(x + ln * f * math.cos(aa)), int(y + 98 + ln * f * math.sin(aa))), INK, 7, AA)
        cv2.circle(L, (cx, cy), 20, INK, -1, AA)
    return L
def s8(L):
    tg = T(8, "Gewissen"); te = T(8, "Einzelgespräche"); tT = T(8, "Termin")
    pface(L, 250, 640, 56, MINT, False)
    sp = ease((TA - tg) / 0.5) * (1 - ease((TA - tg - 0.9) / 0.4))
    if sp > 0.02: sparks(L, 250, 580, 66, GOLD, 8, sp, TA)
    pp = pop(te - 0.1, 0.35)
    if pp > 0: pface(L, 830, 640, 56, fade(PARENT, WHITE, pp), False)
    pq = pop(te + 0.4, 0.3) * (1 - pop(tT - 0.1, 0.25))
    if pq > 0.02:
        bubble(L, 765, 470, 875, 550, 790, WHITE, INK)
        TXT.append((820, 510, "?", HEAD(62), fade(GOLD, WHITE, pq), "mm"))
    pb = ease((TA + 0.5) / 0.6); oy = int((1 - pb) * 60)
    rrect(L, 320, 220 + oy, 760, 800 + oy, 26, fill=(176, 132, 84), line=INK, th=6)
    rrect(L, 350, 280 + oy, 730, 770 + oy, 10, fill=PAPER, line=INK, th=3)
    rrect(L, 470, 190 + oy, 610, 270 + oy, 14, fill=(150, 150, 150), line=INK, th=5)
    sx0, sy0, sx1, sy1 = 375, 360 + oy, 715, 650 + oy
    rrect(L, sx0 + 8, sy0 + 10, sx1 + 8, sy1 + 10, 12, fill=GREYL)
    rrect(L, sx0, sy0, sx1, sy1, 12, fill=WHITE, line=INK, th=5)
    cv2.rectangle(L, (sx0 + 3, sy0 + 3), (sx1 - 3, sy0 + 60), DG, -1, AA)
    cv2.circle(L, (sx0 + 40, sy0 + 31), 13, WHITE, -1, AA)
    tip = None
    t0 = T(8, "und"); nl = 4
    for k in range(nl):
        a0 = t0 + k * 0.45; p = min(max((TA - a0) / 0.4, 0), 1)
        y = sy0 + 110 + k * 46; xe = sx1 - 36 - (k % 2) * 70 - (3 - k) * 10
        if p > 0:
            xx = int(sx0 + 36 + (xe - sx0 - 36) * p)
            cv2.line(L, (sx0 + 36, y), (xx, y), MINT, 12, AA)
            if p < 1: tip = (xx, y)
    if TA > t0 + nl * 0.45: tip = None
    elif tip is None and TA > t0: tip = (sx0 + 36, sy0 + 110)
    pg = pop(tT - 0.1, 0.35)
    if pg > 0:
        cx, cy = 690, sy0 + 36
        cv2.circle(L, (cx, cy), int(56 * pg), GOLD, -1, AA); cv2.circle(L, (cx, cy), int(56 * pg), GOLDD, 7, AA)
        check(L, cx - 2, cy + 2, 64, DG, 14, min(max((TA - tT + 0.05) / 0.35, 0), 1))
        sparks(L, cx, cy, 66, GOLD, 8, ease((TA - tT) / 0.4), 0.3)
    if tip is not None:
        tx, ty = tip; a = math.radians(-50)
        ux, uy = math.cos(a), math.sin(a)
        pts = np.array([(tx, ty), (tx + 16 * ux - 8 * uy, ty + 16 * uy + 8 * ux), (tx + 120 * ux - 8 * uy, ty + 120 * uy + 8 * ux), (tx + 120 * ux + 8 * uy, ty + 120 * uy - 8 * ux), (tx + 16 * ux + 8 * uy, ty + 16 * uy - 8 * ux)], np.int32)
        cv2.fillPoly(L, [pts], GOLD, AA); cv2.polylines(L, [pts], True, INK, 4, AA)
    return L
def s9(L):
    tp = T(9, "Ende"); tt = T(9, "Typ")
    g = ease((TA - tp + 0.2) / 0.5); g2 = ease((TA - tp - 0.2) / 0.9)
    PC, PE = (214, 240, 236), MINT
    pa = max(ease((TA - tt) / 0.35) * (1 - ease((TA - tt - 0.8) / 0.5)), 0)
    fillc = fade(MINT, PC, 0.7 * pa)
    for col, th in ((PE, 150), (fillc, 128)):
        cv2.line(L, (540, 1110), (540, int(1110 + (800 - 1110) * g)), col, th, AA)
        if g2 > 0:
            for tgt in ((250, 330), (830, 330)):
                pts = [bez((540, 800), (540, 560), tgt, k / 24 * g2) for k in range(25)]
                cv2.polylines(L, [np.array(pts, np.int32)], False, col, th - 20 if th == 128 else th - 10, AA)
    if g2 > 0.9:
        for tgt, ang in (((250, 330), -2.2), ((830, 330), -0.94)):
            pts = [(tgt[0] + 70 * math.cos(ang), tgt[1] + 70 * math.sin(ang)), (tgt[0] + 70 * math.cos(ang + 2.4), tgt[1] + 70 * math.sin(ang + 2.4)), (tgt[0] + 70 * math.cos(ang - 2.4), tgt[1] + 70 * math.sin(ang - 2.4))]
            cv2.fillPoly(L, [np.array(pts, np.int32)], fade(MINT, DG, 0.5 * pa), AA)
    person(L, 540, 930 + int(3 * math.sin(TA * 3)), 80, DG)
    pq = pop(T(9, "entscheiden,") - 0.1, 0.3) * (1 - pop(tt - 0.1, 0.3))
    if pq > 0.02:
        bubble(L, 610, 790, 740, 870, 630, WHITE, INK); TXT.append((675, 830, "?", HEAD(62), fade(GOLD, WHITE, pq), "mm"))
    return L
def s10(L):
    bg = DG
    headline(bg, WHITE, ["Und bei dir?"], 205, 100, [-1.0])
    tl = T(10, "lange")
    cx, cy = 540, 680 + int(14 * math.sin(TA * 2.6))
    TXT.append((cx, cy, "?", HEAD(640), GOLD, "mm"))
    x0, x1, y0, y1 = 200, 880, 1030, 1086
    bm = np.zeros(L.shape[:2], np.uint8)
    pts = rpts(x0, y0, x1, y1, 28); cv2.fillPoly(bm, [pts], 255, AA)
    p = min(max((TA - tl) / (T(10, "Elternabend?") + 0.6 - tl), 0), 1); p = p * p * (3 - 2 * p)
    fm = np.zeros_like(bm); cv2.rectangle(fm, (x0, y0), (int(x0 + (x1 - x0) * p), y1), 255, -1)
    fill = (bm > 0) & (fm > 0)
    L[bm > 0] = fade(WHITE, bg, 0.12)
    L[fill] = MINT
    cv2.polylines(L, [pts], True, WHITE, 6, AA)
    return L
STILLS = {1: [-0.3, 0.8, 1.9, 2.4, 3.0], 2: [0.1, 1.0, 1.8, 3.3, 4.2], 3: [0.1, 0.9, 1.5, 3.0, 4.3, 4.8], 4: [0.1, 1.6, 3.5, 4.5, 5.6, 8.0], 5: [0.2, 1.0, 2.3, 3.2, 4.2], 6: [0.2, 1.2, 2.6, 3.8, 5.4, 6.2, 7.0, 7.6], 7: [0.2, 1.0, 2.2, 3.0, 4.2, 4.9], 8: [0.3, 1.5, 3.6, 5.0, 5.9, 6.6, 7.3], 9: [0.2, 1.0, 2.0, 2.9, 3.4, 4.0], 10: [0.1, 0.8, 1.6, 2.6, 3.0]}
SCENES = {1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10}
PATH = {3: [(0.2, 1.0, 540, 675), (1.3, 1.55, 730, 720), (4.0, 1.6, 720, 700), (4.9, 1.0, 540, 675)],
        6: [(4.2, 1.0, 540, 675), (5.1, 1.5, 540, 600), (6.9, 1.55, 540, 600), (7.65, 1.0, 540, 675)],
        8: [(4.3, 1.0, 540, 675), (5.2, 1.5, 540, 520), (6.6, 1.55, 540, 520), (7.5, 1.0, 540, 675)]}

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
    return cv2.warpAffine(L, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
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

CHROME = {}
def chrome_for(i):
    if i not in CHROME: CHROME[i] = load(f"chrome/c_{i}.png")
    return CHROME[i]
def frame(i, ta):
    global TA
    TA = ta; TXT.clear()
    bg = DG if i in dark else WHITE
    L = np.empty((H, W, 3), np.uint8); L[:] = bg
    L = SCENES[i](L)
    L = text(L, TXT) if TXT else L
    L = zoom(L, i, ta)
    # Chrome (Kicker, Logo, Handle) immer unzoomed darueber: keine Randfragmente
    ch = chrome_for(i)
    L[:125] = ch[:125]; L[1175:1310, 60:230] = ch[1175:1310, 60:230]; L[1262:1310, 850:1020] = ch[1262:1310, 850:1020]
    sc = SH / H; tw = int(W * sc)
    small = cv2.resize(L, (tw, SH), interpolation=cv2.INTER_AREA)
    canvas = np.empty((1920, 1080, 3), np.uint8); canvas[:] = bg
    x = (1080 - tw) // 2; canvas[SLIDE_Y:SLIDE_Y + SH, x:x + tw] = small
    return caption(canvas, i, ta)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        os.makedirs("stills", exist_ok=True)
        pts = STILLS
        for i, tl in pts.items():
            for t in tl: cv2.imwrite(f"stills/s{i}_{t}.png", cv2.cvtColor(frame(i, t), cv2.COLOR_RGB2BGR))
    else:
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS),
            "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "stumm.mp4"], stdin=subprocess.PIPE)
        for i in range(1, NS + 1):
            for f in range(int(FPS * DUR[i - 1])):
                proc.stdin.write(frame(i, (f / FPS - A0) * K).tobytes())
        proc.stdin.close(); proc.wait(); print("fertig", sum(DUR))
