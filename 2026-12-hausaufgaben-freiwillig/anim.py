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
def s1(L):
    bg = DG
    headline(bg, WHITE, ["Hausaufgaben"], 205, 100, [-1.0])
    ang = 6 * math.sin(TA * 3.4) + 2
    heft(L, 540, 760, 460, 600, ang, WHITE, nl=7)
    p1 = pop(T(1, "unnötig") - 0.1, 0.3); L = stamp(L, "UNNÖTIG", 560, 700, -9, RED, p1)
    p2 = pop(T(1, "zeitgemäß.") - 0.5, 0.3); L = stamp(L, "VERALTET", 520, 900, 7, GOLDD, p2)
    return L
def s2(L):
    tl = T(2, "freiwillig.")
    lab(540, 300, "Hauptfächer", 60, DG, 1, h=True)
    q = ease((TA - tl + 0.25) / 0.4)
    x0, y0, x1, y1 = 320, 380, 760, 540
    col = fade(MINT, RED, q)
    rrect(L, x0, y0, x1, y1, 80, fill=col)
    cv2.circle(L, (int(lerp(x0 + 80, x1 - 80, q)), 460), 62, WHITE, -1, AA)
    lab(540, 615, "freiwillig" if q > 0.5 else "Pflicht", 52, col, 1, h=True)
    pa = pop(T(2, "älteren"), 0.4)
    if pa > 0:
        for k in range(3): person(L, 380 + k * 160, 800, 52 + k * 6, fade(MINT, WHITE, pa))
        lab(540, 905, "ältere Jahrgänge", 36, GREY, pa)
    pn = pop(T(2, "Nebenfächern"), 0.4)
    if pn > 0:
        lab(360, 1030, "Nebenfächer", 50, DG, pn, h=True)
        sheet(L, 640, 975, 150, 120, 2)
        cross(L, 715, 1035, 62, (TA - T(2, "keine")) / 0.35)
    return L
def s3(L):
    tv = T(3, "verpflichtende")
    heft(L, 540, 480, 320, 400, -3)
    pc = (TA - tv + 0.1) / 0.5
    check(L, 560, 500, 130, MINT, 18, min(max(pc, 0), 1))
    L = stamp(L, "PFLICHT", 540, 730, -6, DG, pop(tv, 0.3))
    ta = T(3, "anschaue.") - 0.6; pa = pop(ta, 0.4)
    if pa > 0: lens(L, int(lerp(900, 700, pa)), int(lerp(300, 380, pa)), 70)
    tk = T(3, "KI"); pk = pop(tk, 0.3)
    if pk > 0:
        battery(L, 130, 860, 120, 200, 0.12)
        lab(190, 810, "KI", 46, INK, pk, h=True)
    pe = pop(T(3, "Eltern"), 0.4)
    if pe > 0:
        person(L, 560, 1070, 50, fade(MINT, WHITE, pe))
        person(L, 720, 1050, 80, fade(PARENT, WHITE, pe)); person(L, 880, 1050, 80, fade(PARENT, WHITE, pe))
    return L
def s4(L):
    tw = T(4, "Wiederholen")
    sheet(L, 400, 260, 280, 250, 3)
    pr = min(max((TA - tw + 0.3) / 0.8, 0), 1); e = 200 + 250 * pr
    cv2.ellipse(L, (540, 385), (230, 190), 0, 200, int(e), MINT, 10, AA)
    if pr > 0.05:
        pt = lambda d: (540 + 230 * math.cos(math.radians(d)), 385 + 190 * math.sin(math.radians(d)))
        arrow(L, pt(e - 8), pt(e), MINT, 10, 34)
    lab(850, 330, "bleibt", 52, MINT, pop(T(4, "weiterhin"), 0.4), h=True)
    pe = pop(T(4, "entfällt"), 0.4)
    if pe > 0:
        cv2.line(L, (120, 700), (960, 700), fade(GREYL, WHITE, pe), 6, AA)
        lab(540, 765, "entfällt: die Bestrafung", 48, RED, pe, h=True)
    items = [(220, "Eintrag", "Einträge,"), (540, "Elternbrief", "Elternbriefe,"), (860, "Gespräch", "Gespräche")]
    for k, (x, name, w) in enumerate(items):
        tt = T(4, w); p = pop(tt - 0.2, 0.3)
        if p <= 0: continue
        if k == 0:
            rrect(L, x - 90, 900, x + 90, 1060, 12, fill=PAPER, line=INK, th=5); cv2.line(L, (x - 60, 950), (x + 60, 950), GREYL, 7, AA); cv2.line(L, (x - 60, 990), (x + 20, 990), RED, 7, AA)
        elif k == 1: mail(L, x, 980, 190)
        else:
            bubble(L, x - 100, 900, x + 100, 1020, x - 40, WHITE, INK); cv2.line(L, (x - 60, 950), (x + 60, 950), GREYL, 7, AA); cv2.line(L, (x - 60, 985), (x + 30, 985), GREYL, 7, AA)
        cross(L, x, 980, 62, (TA - tt - 0.1) / 0.3, 14)
    return L
def s5(L):
    ts = T(5, "Studien")
    ps = pop(ts, 0.4)
    if ps > 0:
        for k, c in enumerate([MINT, (68, 130, 160), GOLDD]):
            rrect(L, 130, 780 - k * 70, 400, 840 - k * 70, 8, fill=fade(c, WHITE, ps), line=INK, th=4)
        lens(L, 330, 560, 70) if ps > 0.5 else None
    cv2.line(L, (520, 300), (520, 900), INK, 7, AA); cv2.line(L, (520, 900), (960, 900), INK, 7, AA)
    for k in range(1, 5): cv2.line(L, (505, 900 - k * 120), (535, 900 - k * 120), GREY, 5, AA)
    tk = T(5, "kleinen"); pb = ease((TA - tk + 0.3) / 0.6)
    if pb > 0: rrect(L, 680, 900 - int(80 * pb), 820, 900, 8, fill=MINT)
    lab(750, 960, "Effekt", 40, DG, pop(T(5, "Effekt"), 0.3))
    lab(750, 1030, "Ø Studien", 36, GREY, pop(T(5, "Durchschnitt"), 0.3))
    return L
def s6(L):
    tab = T(6, "ab"); tki = T(6, "KI")
    heft(L, 250, 400, 190, 240, -4, PAPER, nl=4)
    heft(L, 560, 400, 190, 240, 3, PAPER, nl=4)
    person(L, 250, 640, 55, MINT); person(L, 560, 640, 55, MINT)
    pa = ease((TA - tab + 0.1) / 0.5)
    if pa > 0: arrow(L, (350, 430), (350 + 100 * pa, 430), RED, 10, 28)
    pk = pop(tki, 0.4)
    phone(L, 770, 300, 960, 700)
    if pk > 0:
        TXT.append((865, 420, "KI", HEAD(70), fade(MINT, WHITE, pk), "mm"))
        for k in range(3):
            y = 500 + k * 36; cv2.line(L, (810, y), (920 - (k % 2) * 40, y), fade(GREYL, WHITE, pk), 7, AA)
        sheet(L, 800, int(lerp(720, 790, pk)), 130, 110, 1)
    to = T(6, "Ob")
    pq = pop(to, 0.4)
    if pq > 0:
        heft(L, 540, 960, 260, 300, 0, PAPER, nl=5)
        lens(L, int(lerp(300, 620, pq)), int(lerp(1010, 960, pq)), 62)
        tg = T(6, "gewährleisten.")
        TXT.append((900, 960 + int(10 * math.sin(TA * 4)), "?", HEAD(160), fade(GOLD, WHITE, pop(tg - 0.4, 0.4)), "mm"))
    return L
def s7(L):
    tm = T(7, "machen."); tr_ = T(7, "regelmäßig"); te = T(7, "Engagement."); tmi = T(7, "Mitarbeit")
    heft(L, 200, 410, 210, 260, -3, PAPER, nl=4)
    check(L, 215, 430, 100, MINT, 14, min(max((TA - tm + 0.3) / 0.5, 0), 1))
    for k in range(5):
        p = pop(tr_ + 0.18 * k, 0.25)
        if p > 0: check(L, 400 + k * 85, 330 + int((1 - p) * 20), 50, MINT, 10, p)
    pm = pop(tmi - 0.1, 0.4)
    if pm > 0:
        sc = 0.8 + 0.2 * pm
        rrect(L, int(540 - 190 * sc), int(520 - 55 * sc), int(540 + 190 * sc) + 160, int(520 + 55 * sc), 40, fill=fade(MINT, WHITE, pm))
        TXT.append((int(540 + 40 * sc) + 80, 520, "Mitarbeit  +", HEAD(int(46 * sc)), fade(WHITE, WHITE, pm), "mm"))
    person(L, 260, 860, 75, MINT)
    if TA > te: heart(L, 410, 770, 90)
    person(L, 820, 860, 85, DG)
    tl = T(7, "Lösungen"); pl = pop(tl - 0.3, 0.6)
    if pl > 0:
        x = int(lerp(700, 520, pl)); sheet(L, x, 690, 190, 170, 2)
        check(L, x + 95, 800, 55, MINT, 10, 1)
    tn = T(7, "nächsten"); pc = pop(tn - 0.2, 0.4)
    if pc > 0:
        clock(L, 300, 1040, 70, 0, 300, fade(DG, WHITE, pc))
        lab(580, 1040, "nächste Stunde", 36, GREY, pc)
    tf = T(7, "Fragen."); pf = pop(tf - 0.4, 0.4)
    if pf > 0:
        bubble(L, 70, 590, 250, 680, 150, WHITE, INK)
        TXT.append((160, 635, "?", HEAD(70), fade(GOLD, WHITE, pf), "mm"))
    tp = T(7, "Eltern"); pe = pop(tp - 0.1, 0.4)
    if pe > 0:
        person(L, 900, 1070, 62, fade(PARENT, WHITE, pe))
        check(L, 790, 1040, 70, MINT, 14, min(max((TA - T(7, "besprochen.") + 0.1) / 0.5, 0), 1))
    return L
def s8(L):
    tm = T(8, "Manche"); td = T(8, "Doch:"); tw = T(8, "wissen"); tdu = T(8, "dürfen"); tv = T(8, "verlangen,"); tal = T(8, "älteren"); te = T(8, "Eigenverantwortung")
    pp = pop(tm, 0.4)
    person(L, 180, 900, 85, fade(PARENT, WHITE, max(pp, 0.0001)))
    person(L, 900, 900, 85, fade(PARENT, WHITE, max(pp, 0.0001)))
    pq = pop(tm + 0.9, 0.3) * (1 - pop(td - 0.1, 0.3))
    if pq > 0.02:
        bubble(L, 110, 540, 340, 700, 170, WHITE, INK)
        TXT.append((225, 620, "?", HEAD(100), fade(GOLD, WHITE, pq), "mm"))
    pw = pop(tw, 0.4)
    if pw > 0:
        sheet(L, 440, 270, 200, 170, 2)
        cv2.line(L, (440, 400), (260, 800), fade(GREY, WHITE, pw), 5, AA); cv2.line(L, (640, 400), (820, 800), fade(GREY, WHITE, pw), 5, AA)
    g = ease((TA - tal) / 1.0)
    cs = int(lerp(48, 105, g))
    person(L, 540, 900, cs, MINT)
    pd = pop(tdu, 0.3) * (1 - pop(tal - 0.1, 0.3))
    if pd > 0.02:
        bubble(L, 110, 540, 340, 700, 170, WHITE, INK)
        sheet(L, 130, 570, 110, 100, 1)
        TXT.append((290, 620, "!", HEAD(100), fade(RED, WHITE, pd), "mm"))
    pe = ease((TA - tv + 0.3) / 0.5)
    if pe > 0 and TA < tal + 0.6:
        arrow(L, (270, 920), (270 + 150 * pe, 920), PARENT, 12, 30); arrow(L, (810, 920), (810 - 150 * pe, 920), PARENT, 12, 30)
    if TA > te: heart(L, 540, 640, 90)
    pf = pop(T(8, "sich,"), 0.4)
    if pf > 0: cv2.circle(L, (540, 880), int(165 * pf), GOLD, 8, AA)
    pt = pop(T(8, "Lehrer.") - 0.9, 0.4)
    if pt > 0:
        person(L, 940, 470, 55, fade(DG, WHITE, pt))
        cross(L, 940, 470, 80, (TA - T(8, "Lehrer.") + 0.1) / 0.35, 14)
    return L
def s9(L):
    tl = T(9, "Leistung"); tn = T(9, "nach,")
    cv2.line(L, (150, 260), (150, 620), INK, 7, AA); cv2.line(L, (150, 620), (930, 620), INK, 7, AA)
    gp = min(max((TA - tl) / max(tn + 0.5 - tl, 0.3), 0), 1)
    pts = [(170, 340), (330, 360), (480, 330), (620, 440), (760, 520), (900, 580)]
    n = len(pts) - 1; seg = gp * n
    for k in range(n):
        f = min(max(seg - k, 0), 1)
        if f > 0: cv2.line(L, pts[k], (int(pts[k][0] + (pts[k + 1][0] - pts[k][0]) * f), int(pts[k][1] + (pts[k + 1][1] - pts[k][1]) * f)), RED, 12, AA)
    tv = T(9, "verpflichtend.")
    pk = pop(T(9, "Kind") - 0.2, 0.4)
    heft(L, 540, 800, 280, 330, -2, PAPER, nl=5)
    if pk > 0: cv2.circle(L, (540, 800), int(215 * pk), GOLD, 8, AA)
    L = stamp(L, "PFLICHT", 540, 820, -8, DG, pop(tv - 0.3, 0.3))
    pa = pop(T(9, "Absprache") - 0.2, 0.4)
    if pa > 0:
        person(L, 170, 1075, 85, fade(MINT, WHITE, pa)); person(L, 910, 1075, 85, fade(PARENT, WHITE, pa))
        arrow(L, (290, 1040), (430, 1040), fade(GREY, WHITE, pa), 8, 22); arrow(L, (790, 1040), (650, 1040), fade(GREY, WHITE, pa), 8, 22)
    return L
def s10(L):
    bg = DG
    person(L, 250, 880, 110, MINT)
    tq = T(10, "Wie"); pq = ease((TA - tq - 0.1) / 0.4)
    if pq > 0:
        oy = int((1 - pq) * 30)
        rrect(L, 120, 340 - oy, 800, 640 - oy, 44, fill=WHITE)
        cv2.fillPoly(L, [np.array([(210, 638 - oy), (300, 638 - oy), (250, 705 - oy)], np.int32)], WHITE, AA)
        sheet(L, 200, 390 - oy, 190, 170, 2)
        check(L, 560, 480 - oy, 110, MINT, 16, 1); cross(L, 700, 480 - oy, 52, 1, 14)
        TXT.append((630, 595 - oy, "?", HEAD(70), GOLD, "mm"))
    p = ease((TA - T(10, "Schreib") + 0.2) / 0.5)
    if p > 0:
        oy = int((1 - p) * 40); col = fade(WHITE, bg, p)
        rrect(L, 140, 990 + oy, 940, 1120 + oy, 44, fill=None, line=col, th=6)
        for k in range(3):
            a = 0.35 + 0.65 * (math.sin(TA * 5 - k * 0.9) * 0.5 + 0.5)
            cv2.circle(L, (440 + k * 100, 1055 + oy), 20, fade(MINT, bg, a * p), -1, AA)
    return L
SCENES = {1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10}
PATH = {2: [(5.4, 1.0, 540, 675), (6.8, 1.45, 540, 520), (8.0, 1.55, 540, 540), (8.7, 1.0, 540, 675)],
        5: [(2.4, 1.0, 540, 675), (3.7, 1.4, 700, 820), (5.0, 1.5, 700, 830), (5.7, 1.0, 540, 675)],
        7: [(4.8, 1.0, 540, 675), (6.4, 1.45, 640, 480), (7.6, 1.55, 640, 500), (8.2, 1.0, 540, 675)],
        8: [(9.4, 1.0, 540, 675), (11.4, 1.5, 540, 770), (13.2, 1.6, 540, 760), (14.1, 1.0, 540, 675)]}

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
        pts = {1: [1.0], 2: [4.0, 7.0], 3: [3.0], 4: [8.8, 13.5], 5: [3.5], 6: [3.0], 7: [1.5, 3.8, 6.5, 9.0, 12.0, 14.0], 8: [1.5, 3.5, 5.5, 8.5, 12.0, 14.0, 15.6], 9: [4.0], 10: [1.5]}
        for i, tl in pts.items():
            for t in tl: cv2.imwrite(f"stills/s{i}_{t}.png", cv2.cvtColor(frame(i, t), cv2.COLOR_RGB2BGR))
    else:
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS),
            "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "stumm.mp4"], stdin=subprocess.PIPE)
        for i in range(1, NS + 1):
            for f in range(int(FPS * DUR[i - 1])):
                proc.stdin.write(frame(i, (f / FPS - A0) * K).tobytes())
        proc.stdin.close(); proc.wait(); print("fertig", sum(DUR))
