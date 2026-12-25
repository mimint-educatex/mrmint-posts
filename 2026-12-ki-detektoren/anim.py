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
GOLDT = GOLDD
TINT = (222, 242, 238)
def glass(L, cx, cy, r, alpha=0.5, col=WHITE):
    m = np.zeros(L.shape[:2], np.uint8); cv2.circle(m, (cx, cy), r, 255, -1, AA)
    ov = L.copy(); ov[m > 0] = col
    L[:] = cv2.addWeighted(ov, alpha, L, 1 - alpha, 0)
def lens2(L, cx, cy, r, col, th, handle=1.0, alpha=0.0):
    if alpha > 0: glass(L, cx, cy, r, alpha)
    cv2.circle(L, (cx, cy), r, col, th, AA)
    cv2.line(L, (cx + int(r * 0.72), cy + int(r * 0.72)), (cx + int(r * (0.72 + 0.8 * handle)), cy + int(r * (0.72 + 0.8 * handle))), col, int(th * 1.9), AA)
def barfill(L, x0, y0, x1, y1, r, frac, col):
    m = np.zeros(L.shape[:2], np.uint8); cv2.fillPoly(m, [rpts(x0, y0, x1, y1, r)], 255, AA)
    top = int(y1 - (y1 - y0) * frac); m[:top] = 0
    L[m > 0] = col
def uni(L, cx, cy, s):
    cv2.fillPoly(L, [np.array([(cx - 70 * s, cy - 30 * s), (cx, cy - 80 * s), (cx + 70 * s, cy - 30 * s)], np.int32)], DG, AA)
    for k in (-1, 0, 1): cv2.rectangle(L, (int(cx + k * 40 * s - 11 * s), int(cy - 20 * s)), (int(cx + k * 40 * s + 11 * s), int(cy + 40 * s)), MINT, -1, AA)
    cv2.rectangle(L, (int(cx - 78 * s), int(cy + 40 * s)), (int(cx + 78 * s), int(cy + 58 * s)), DG, -1, AA)
def pencil(L, x, y, p=1.0):
    ux, uy = 0.62, -0.78; nx, ny = 0.78, 0.62
    def pt(a, b): return (int(x + ux * a + nx * b), int(y + uy * a + ny * b))
    cv2.fillPoly(L, [np.array([pt(0, 0), pt(46, -14), pt(46, 14)], np.int32)], (232, 200, 160), AA)
    cv2.fillPoly(L, [np.array([pt(0, 0), pt(14, -4), pt(14, 4)], np.int32)], INK, AA)
    cv2.fillPoly(L, [np.array([pt(46, -14), pt(210, -14), pt(210, 14), pt(46, 14)], np.int32)], GOLD, AA)
    cv2.polylines(L, [np.array([pt(46, -14), pt(210, -14), pt(210, 14), pt(46, 14)], np.int32)], True, GOLDD, 4, AA)
    cv2.fillPoly(L, [np.array([pt(210, -14), pt(240, -14), pt(240, 14), pt(210, 14)], np.int32)], (240, 150, 140), AA)
def scribble(L, x0, x1, y, p, col=DG, th=7):
    n = int((x1 - x0) / 12); pts = [(x0 + 12 * k, y + (10 if k % 2 else -10) + int(6 * math.sin(k * 0.9))) for k in range(n + 1)]
    m = max(int(len(pts) * min(max(p, 0), 1)), 0)
    if m >= 2: cv2.polylines(L, [np.array(pts[:m], np.int32)], False, col, th, AA)
    return pts[m - 1] if m >= 1 else (x0, y)
def tool(L, cx, cy, kind, col):
    if kind == 0:
        cv2.line(L, (cx - 18, cy + 24), (cx + 12, cy - 14), INK, 9, AA); cv2.rectangle(L, (cx - 6, cy - 28), (cx + 26, cy - 8), col, -1, AA)
    elif kind == 1:
        cv2.line(L, (cx - 22, cy + 22), (cx + 8, cy - 8), col, 10, AA); cv2.circle(L, (cx + 14, cy - 14), 14, col, 7, AA)
    elif kind == 2:
        cv2.line(L, (cx - 24, cy + 24), (cx + 4, cy - 4), GREY, 6, AA); cv2.line(L, (cx + 4, cy - 4), (cx + 24, cy - 24), col, 16, AA)
    else:
        cv2.circle(L, (cx, cy), 15, col, 8, AA)
        for k in range(6):
            a = k * math.pi / 3; cv2.line(L, (cx + int(15 * math.cos(a)), cy + int(15 * math.sin(a))), (cx + int(27 * math.cos(a)), cy + int(27 * math.sin(a))), col, 8, AA)
def person_row(L, xs, cy, s, col, p=1.0, bg=WHITE, t0=0.0, step=0.12):
    for k, x in enumerate(xs):
        q = pop(t0 + step * k, 0.3)
        if q > 0: person(L, x, cy, int(s * (0.6 + 0.4 * q)), fade(col, bg, q))

# ---------- Szenen ----------
def s1(L):
    bg = DG
    rrect(L, 120, 210, 960, 850, 46, fill=(6, 36, 29), line=WHITE, th=9)
    rrect(L, 160, 250, 920, 810, 22, fill=(236, 246, 243))
    cv2.rectangle(L, (500, 850), (580, 930), (6, 36, 29), -1); cv2.rectangle(L, (500, 850), (580, 930), WHITE, 6, AA)
    rrect(L, 340, 926, 740, 958, 14, fill=(6, 36, 29), line=WHITE, th=6)
    TXT.append((540, 430, "KI?", HEAD(260), DG, "mm"))
    ys = [610, 680, 750]
    for k, y in enumerate(ys): cv2.line(L, (230, y), (850 - (k % 2) * 110, y), (190, 205, 200), 14, AA)
    pd = pop(T(1, "erkennen"), 0.4)
    if pd > 0:
        for k, (xa, xb) in enumerate([(230, 520), (450, 740)]):
            cv2.line(L, (xa, ys[k * 2]), (int(xa + (xb - xa) * pd), ys[k * 2]), GOLD, 14, AA)
    tn = T(1, "nicht"); sh = max(TA - tn, 0.0)
    amp = 0 if TA < tn else min(sh / 0.4, 1) * 16 * math.exp(-max(sh - 1.4, 0) * 2)
    lx = 540 + int(250 * math.sin(TA * 1.5 + 0.4)); ly = 680 + int(24 * math.sin(TA * 2.3))
    lx += int(amp * math.sin(TA * 38)); ly += int(amp * 0.7 * math.cos(TA * 33))
    lens2(L, lx, ly, 92, GOLD, 16, alpha=0.35)
    pq = pop(T(1, "zuverlässig.") - 0.1, 0.35)
    if pq > 0:
        s = 0.7 + 0.3 * pq
        TXT.append((860, 330 + int(10 * math.sin(TA * 6)), "?", HEAD(int(210 * s)), fade(RED, (236, 246, 243), pq), "mm"))
    return L
def s2(L):
    bg = WHITE
    cv2.line(L, (90, 830), (990, 830), GREYL, 8, AA)
    # Schulranzen
    p0 = pop(0.0, 0.4)
    cv2.ellipse(L, (255, 470), (70, 48), 0, 180, 360, DG, 14, AA)
    rrect(L, 130, 470, 380, 830, 40, fill=DG, line=INK, th=6)
    rrect(L, 130, 470, 380, 640, 40, fill=MINT, line=INK, th=6)
    rrect(L, 225, 600, 285, 660, 10, fill=GOLD, line=GOLDD, th=5)
    rrect(L, 160, 700, 350, 800, 18, fill=(30, 110, 95), line=INK, th=5)
    # Lampe
    cv2.ellipse(L, (560, 830), (90, 18), 0, 0, 360, INK, -1, AA)
    cv2.line(L, (560, 826), (560, 660), INK, 14, AA); cv2.line(L, (560, 660), (640, 540), INK, 14, AA)
    cv2.fillPoly(L, [np.array([(600, 520), (710, 520), (780, 620), (530, 620)], np.int32)], MINT, AA)
    cv2.polylines(L, [np.array([(600, 520), (710, 520), (780, 620), (530, 620)], np.int32)], True, INK, 6, AA)
    m = np.zeros(L.shape[:2], np.uint8); cv2.fillPoly(m, [np.array([(545, 630), (765, 630), (860, 828), (450, 828)], np.int32)], 255, AA)
    ov = L.copy(); ov[m > 0] = (255, 236, 160); L[:] = cv2.addWeighted(ov, 0.45, L, 0.55, 0)
    # Chat-Blase
    tc = T(2, "ChatGPT"); pc = pop(tc, 0.35)
    if pc > 0:
        sc = 0.6 + 0.4 * pc; cx, cy = 810, 330; w, h = int(190 * sc), int(120 * sc)
        bubble(L, cx - w, cy - h, cx + w, cy + h, cx - w + 60, TINT, DG)
        for k in range(3): cv2.circle(L, (cx - 70 + k * 70, cy - 20), 16, fade(DG, TINT, 0.4 + 0.6 * (math.sin(TA * 6 - k) * 0.5 + 0.5)), -1, AA)
        cv2.line(L, (cx - 110, cy + 40), (cx + 100, cy + 40), GREY, 9, AA)
        star(L, cx + w - 20, cy - h + 14, int(34 * sc), GOLD)
    tj = T(2, "jeder")
    xs = [200, 370, 540, 710, 880]
    person_row(L, xs, 1078, 58, MINT, t0=tj, bg=WHITE)
    pq = pop(tj + 0.5, 0.4)
    if pq > 0: TXT.append((540, 920 + int(8 * math.sin(TA * 4)), "?", HEAD(140), fade(GOLDT, WHITE, pq), "mm"))
    return L
def s3(L):
    bg = WHITE
    p = pop(0.0, 0.4)
    q = ease((TA - T(3, "abgeschaltet,")) / 0.5)
    col = tuple(int(lerp(MINT[k], (178, 188, 185)[k], q)) for k in range(3))
    cx, cy = 540, 700
    rrect(L, 270, 640, 810, 880, 120, fill=col, line=DG, th=8)
    kx = int(lerp(690, 390, ease((TA - T(3, "abgeschaltet,")) / 0.55)))
    cv2.circle(L, (kx, 760), 98, WHITE, -1, AA); cv2.circle(L, (kx, 760), 98, DG, 8, AA)
    if q < 0.3:
        for k in range(8):
            a = k * math.pi / 4 + TA * 0.7; cv2.line(L, (int(kx + 130 * math.cos(a)), int(760 + 130 * math.sin(a))), (int(kx + 160 * math.cos(a)), int(760 + 160 * math.sin(a))), fade(MINT, WHITE, 1 - q / 0.3), 8, AA)
    pt = pop(T(3, "2023"), 0.35)
    if pt > 0:
        TXT.append((540, 450 - int((1 - pt) * 20), "2023", HEAD(210), fade(DG, WHITE, pt), "mm"))
    pg = pop(T(3, "niedriger"), 0.3)
    if pg > 0:
        rrect(L, 270, 990, 810, 1040, 25, fill=(232, 238, 236), line=DG, th=6)
        barfill(L, 272, 992, 808, 1038, 24, 1.0, (232, 238, 236))
        m = np.zeros(L.shape[:2], np.uint8); cv2.fillPoly(m, [rpts(274, 994, 806, 1036, 22)], 255, AA)
        fw = int(536 * 0.18 * ease((TA - T(3, "niedriger")) / 0.7)); m[:, 274 + fw:] = 0
        L[m > 0] = GOLD
    return L
def s4(L):
    bg = WHITE
    BY0, BY1 = 420, 880; hh = BY1 - BY0
    for (x0, x1) in [(305, 505), (575, 775)]: rrect(L, x0, BY0, x1, BY1, 36, fill=(240, 245, 244), line=INK, th=6)
    tv = T(4, "Viertel")
    f1 = ease((TA - tv + 0.2) / 0.8) * 0.25
    barfill(L, 305, BY0, 505, BY1, 36, f1, GOLD)
    rrect(L, 305, BY0, 505, BY1, 36, line=INK, th=6)
    tn = T(4, "neun")
    f2 = ease((TA - tn) / 0.7) * 0.09
    barfill(L, 575, BY0, 775, BY1, 36, f2, RED)
    rrect(L, 575, BY0, 775, BY1, 36, line=INK, th=6)
    p1 = pop(tv + 0.3, 0.3)
    if p1 > 0: TXT.append((405, 365, "25 %", HEAD(int(78 * (0.8 + 0.2 * p1))), fade(DG, WHITE, p1), "mm"))
    p2 = pop(T(4, "Prozent") + 0.4, 0.3)
    if p2 > 0: TXT.append((675, 365, "9 %", HEAD(int(78 * (0.8 + 0.2 * p2))), fade(RED, WHITE, p2), "mm"))
    pa = pop(T(4, "Testset") - 0.1, 0.4)
    if pa > 0:
        TXT.append((405, 930, "KI", HEAD(54), fade(DG, WHITE, pa), "mm"))
        person(L, 675, 935, 28, fade(MINT, WHITE, pa))
    tf = T(4, "fälschlich")
    pb = pop(tf, 0.35)
    if pb > 0:
        sw = int(10 * math.sin(TA * 22) * (1 if TA < tf + 1.4 else 0.2))
        ang = sw
        bx, by = 845, 560
        cv2.ellipse(L, (bx, by), (50, 50), 0, 180, 360, RED, -1, AA)
        cv2.fillPoly(L, [np.array([(bx - 50, by), (bx + 50, by), (bx + 66, by + 48), (bx - 66, by + 48)], np.int32)], RED, AA)
        cv2.circle(L, (bx + int(sw * 0.8), by + 62), 13, RED, -1, AA); cv2.circle(L, (bx, by - 58), 9, RED, -1, AA)
        for sg in (-1, 1):
            for k in range(2): cv2.ellipse(L, (bx, by + 10), (66 + k * 22, 66 + k * 22), 0, 200 + (-1 if sg < 0 else 0) * 0 + (0 if sg < 0 else 120), 240 + (0 if sg < 0 else 120), RED, 6, AA)
    return L
def lensmini(L, cx, cy, r, col=INK):
    cv2.circle(L, (cx, cy), r, col, 6, AA); cv2.line(L, (cx + int(r * 0.7), cy + int(r * 0.7)), (cx + int(r * 1.45), cy + int(r * 1.45)), col, 9, AA)
def s5(L):
    bg = WHITE
    ts = T(5, "Studie")
    reds = {1, 2, 4, 6, 7, 9}; tu = T(5, "über")
    order = sorted(reds)
    for k in range(10):
        c, r = k % 5, k // 5; x = 150 + 170 * c; y = 360 + 230 * r
        p = pop(0.15 + 0.12 * k, 0.3)
        if p <= 0: continue
        q = pop(tu + 0.13 * order.index(k), 0.25) if k in reds else 0.0
        fillc = fade((250, 214, 208), (214, 240, 236), q); linec = fade(RED, MINT, q); lc = fade((236, 150, 140), (150, 205, 198), q)
        sc = 0.7 + 0.3 * p; w, h = int(150 * sc), int(190 * sc); cx, cy = x + 75, y + 95 - int((1 - p) * 20)
        rrect(L, cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2, 12, fill=fillc, line=linec, th=5)
        for j in range(5): cv2.line(L, (cx - w // 2 + 22, cy - h // 2 + 36 + j * 30), (cx + w // 2 - 22 - (j % 2) * 40, cy - h // 2 + 36 + j * 30), lc, 7, AA)
    for k in range(7):
        pl = pop(T(5, "Sieben") + 0.12 * k, 0.25)
        if pl > 0: lensmini(L, 245 + k * 100, 255 + int((1 - pl) * -20), int(26 * (0.6 + 0.4 * pl)), INK)
    pf = pop(T(5, "Nicht-Muttersprachlern"), 0.4)
    if pf > 0: person(L, 230, 1005, 95, fade(MINT, WHITE, pf))
    pl = pop(tu, 0.35)
    if pl > 0: TXT.append((660, 960, "60 %+", HEAD(int(180 * (0.85 + 0.15 * pl))), fade(RED, WHITE, pl), "mm"))
    return L
def s6(L):
    bg = WHITE
    p0 = pop(0.1, 0.4)
    t14 = T(6, "vierzehn")
    # Werkzeugkasten
    if p0 > 0:
        cv2.polylines(L, [np.array([(340, 650), (340, 560), (740, 560), (740, 650)], np.int32)], False, DG, 20, AA)
        rrect(L, 140, 640, 940, 960, 30, fill=(214, 240, 236), line=DG, th=9)
        cv2.line(L, (140, 700), (940, 700), DG, 6, AA)
        rrect(L, 500, 676, 580, 724, 10, fill=GOLD, line=GOLDT, th=5)
    pu = pop(T(6, "Hochschule") - 0.2, 0.4)
    if pu > 0: uni(L, 200, 450, 1.1 * pu)
    cnt = 0 if TA < t14 else min(14, int((TA - t14) / 0.07) + 1)
    if cnt > 0: TXT.append((560, 440, str(cnt), HEAD(220), DG, "mm"))
    cols = [MINT, DG, GOLDT, MINT]
    for k in range(14):
        if k >= cnt: continue
        c, r = k % 7, k // 7; x = 540 + (c - 3) * 98; y = 790 + r * 120
        pk = ease((TA - t14 - 0.07 * k) / 0.2)
        rrect(L, x - 42, y - 42, x + 42, y + 42, 12, fill=WHITE, line=GREYL, th=4)
        tool(L, x, y, k % 4, cols[k % 4])
    tw = T(6, "weder")
    pc = (TA - tw) / 0.5
    if pc > 0:
        sh = int(8 * math.sin(TA * 30) * max(0, 1 - (TA - tw) * 2))
        cross(L, 540 + sh, 800, 190, pc, 30)
    return L
def s7(L):
    bg = WHITE
    ps = pop(0.0, 0.4)
    if ps > 0:
        sc = 0.8 + 0.2 * ps
        for px in (360, 720): rrect(L, px - 20, 500, px + 20, 650, 6, fill=DG)
        cv2.line(L, (180, 650), (900, 650), GREYL, 8, AA)
        x0, x1, y0, y1 = int(540 - 310 * sc), int(540 + 310 * sc), int(375 - 125 * sc), int(375 + 125 * sc)
        rrect(L, x0, y0, x1, y1, 26, fill=TINT, line=DG, th=10)
        TXT.append((540, 335, "Landeszentrum", HEAD(int(70 * sc)), DG, "mm"))
        TXT.append((540, 430, "BW", HEAD(int(96 * sc)), MINT, "mm"))
    th = T(7, "hundertprozentige"); te = T(7, "Erkennung")
    p1 = pop(th, 0.35)
    if p1 > 0: TXT.append((540, 800, "100 %", HEAD(int(170 * (0.85 + 0.15 * p1))), fade(INK, WHITE, p1), "mm"))
    q = ease((TA - te - 0.1) / 0.35)
    if q > 0:
        cv2.line(L, (300, 830), (300 + int(480 * q), 830 - int(70 * q)), RED, 20, AA)
    pl = pop(T(7, "Tools"), 0.35)
    if pl > 0:
        lens2(L, 300, 975, int(52 * pl), INK, 9, alpha=0.0)
        cross(L, 322, 997, 62, (TA - WORDS[7][-3][1]) / 0.35, 16)
    pe = pop(T(7, "empfehlen.") - 0.1, 0.4)
    if pe > 0:
        heart(L, 640, 975, int(140 * (0.7 + 0.3 * pe)))
        check(L, 790, 975, 90, MINT, 20, min(max((TA - T(7, "empfehlen.") - 0.2) / 0.5, 0), 1))
    return L
def s8(L):
    bg = WHITE
    pl = ease((TA - T(8, "Aufgaben,") + 0.3) / 0.4)
    heft(L, 540, 690, 640, 700, 0, PAPER, nl=0)
    ts = [T(8, "Aufgaben,") + 0.3 * k for k in range(3)]
    ys = [470, 600, 730]
    for k, y in enumerate(ys):
        p = pop(ts[k], 0.3)
        if p <= 0: continue
        cv2.circle(L, (330, y), int(36 * p), WHITE, -1, AA); cv2.circle(L, (330, y), int(36 * p), MINT, 6, AA)
        TXT.append((330, y + 2, str(k + 1), HEAD(40), fade(DG, WHITE, p), "mm"))
        cv2.line(L, (400, y), (400 + int(380 * p), y), GREYL, 10, AA)
    tw = T(8, "Lösungsweg"); g = ease((TA - tw) / 0.9)
    if g > 0:
        pts = [(330, 400), (330, 880)]; yy = 400 + int(g * 480)
        cv2.line(L, (330, 400), (330, yy), GOLD, 14, AA)
        if g > 0.99: arrow(L, (330, 840), (330, 905), GOLD, 14, 40)
    pw = pop(tw, 0.35)
    if pw > 0: TXT.append((540, 250, "Weg", HEAD(int(130 * (0.8 + 0.2 * pw))), fade(DG, WHITE, pw), "mm"))
    tn = T(8, "Notizen"); tx = (WORDS[8][-1][1])
    tip = None
    for k, y in enumerate(ys):
        pk = (TA - tn - 0.22 * k) / 0.22
        if pk > 0:
            e = scribble(L, 410, 770, y, pk, DG, 7)
            if 0 < pk < 1: tip = (e[0], e[1])
    if tn <= TA < tn + 0.9 and tip is None: tip = (410, ys[0])
    if tip is not None: pencil(L, tip[0], tip[1] + 6)
    pz = pop(tx - 0.05, 0.35)
    if pz > 0:
        sc = 0.8 + 0.2 * pz
        rrect(L, int(540 - 270 * sc) + 20, int(930 - 62 * sc), int(540 + 270 * sc) + 20, int(930 + 62 * sc), 20, fill=(255, 244, 205), line=GOLDT, th=7)
        star(L, 740, 930, int(38 * sc), GOLD); cv2.line(L, (400, 930), (650, 930), GOLDT, 9, AA)
    return L
def s9(L):
    bg = WHITE
    pf = pop(0.0, 0.4)
    teacher, stud = (300, 840), (780, 840)
    person(L, teacher[0], teacher[1], int(110 * (0.6 + 0.4 * pf)), DG)
    person(L, stud[0], stud[1], int(110 * (0.6 + 0.4 * pf)), MINT)
    tm = T(9, "mündliche"); tq = T(9, "Erklär"); tb = T(9, "bist.")
    for k in range(3):
        p = ease((TA - tm - 0.2 * k) / 0.2) * (1 - ease((TA - tq - 0.25) / 0.25))
        if p > 0.02: cv2.ellipse(L, (teacher[0] + 70, teacher[1] - 100), (30 + k * 26, 30 + k * 26), 0, -42, 42, fade(DG, WHITE, p), 7, AA)
    pq = pop(tq, 0.35)
    if pq > 0:
        sc = 0.75 + 0.25 * pq; cx, cy = 415, 345; w, h = int(200 * sc), int(95 * sc)
        bubble(L, cx - w, cy - h, cx + w, cy + h, 300, (255, 243, 205), DG)
        TXT.append((cx, cy, "Wie?", HEAD(int(110 * sc)), DG, "mm"))
    pa = pop(tb - 0.2, 0.35)
    if pa > 0:
        sc = 0.75 + 0.25 * pa; cx, cy = 690, 545; w, h = int(195 * sc), int(75 * sc)
        bubble(L, cx - w, cy - h, cx + w, cy + h, 770, TINT, DG)
        check(L, cx, cy, 80, MINT, 18, min(max((TA - tb - 0.1) / 0.4, 0), 1))
    return L
def s10(L):
    bg = DG
    bob = int(10 * math.sin(TA * 3))
    person(L, 540, 800, 150, MINT)
    pq = pop(0.0, 0.4)
    TXT.append((540, 450 + bob, "?", HEAD(int(300 * (0.7 + 0.3 * pq))), GOLD, "mm"))
    pt = pop(0.25, 0.4)
    if pt > 0: TXT.append((540, 255, "Und bei dir?", HEAD(100), fade(WHITE, DG, pt), "mm"))
    ps = pop(T(10, "um?") - 0.2, 0.4)
    if ps > 0: heart(L, 830, 760, int(130 * (0.6 + 0.4 * ps)))
    return L
SCENES = {1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10}
PATH = {4: [(4.8, 1.0, 540, 675), (5.9, 1.45, 595, 655), (8.3, 1.5, 595, 665), (9.3, 1.0, 540, 675)],
        7: [(0.5, 1.0, 540, 675), (1.9, 1.5, 540, 520), (3.9, 1.55, 540, 510), (4.9, 1.0, 540, 675)],
        9: [(2.6, 1.0, 540, 675), (3.9, 1.5, 540, 600), (5.3, 1.55, 540, 590), (6.1, 1.0, 540, 675)]}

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

# Chrome (Kicker, Seitenzahl, Logo, Handle) wird NACH dem Zoom als feste Schicht darueber gelegt:
# so gibt es beim Zoom keine vergroesserten Footer- oder Kopfzeilen-Fragmente.
BLANK = {}; CHR = {}
def blank_for(i):
    if i not in BLANK:
        b = np.empty((H, W, 3), np.uint8); b[:] = DG if i in dark else WHITE; BLANK[i] = b
    return BLANK[i]
def chrome_for(i):
    if i in CHR: return CHR[i]
    full = load(f"chrome/c_{i}.png"); bg = np.array(DG if i in dark else WHITE, np.int16)
    keep = np.zeros((H, W), bool); keep[:130] = True; keep[H - 215:, :400] = True; keep[H - 110:, W - 400:] = True
    m = (np.abs(full.astype(np.int16) - bg).sum(2) > 0) & keep
    m = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    CHR[i] = (full, m & keep); return CHR[i]
def frame(i, ta):
    global TA
    TA = ta; TXT.clear()
    L = SCENES[i](blank_for(i).copy())
    L = text(L, TXT) if TXT else L
    L = zoom(L, i, ta)
    full, m = chrome_for(i); L = L.copy(); L[m] = full[m]
    sc = SH / H; tw = int(W * sc); bg = DG if i in dark else WHITE
    small = cv2.resize(L, (tw, SH), interpolation=cv2.INTER_AREA)
    canvas = np.empty((1920, 1080, 3), np.uint8); canvas[:] = bg
    x = (1080 - tw) // 2; canvas[SLIDE_Y:SLIDE_Y + SH, x:x + tw] = small
    return caption(canvas, i, ta)

STILLS = {1: [0.0, 2.6, 4.7], 2: [0.1, 0.8, 4.5, 5.4], 3: [0.3, 2.6, 4.4, 6.0], 4: [0.4, 3.6, 5.2, 6.4, 8.4], 5: [1.0, 3.0, 5.5, 8.7, 10.5],
          6: [0.8, 1.8, 2.7, 3.6, 5.5], 7: [0.3, 1.2, 3.0, 4.0, 5.2, 6.4, 9.4], 8: [0.7, 2.0, 3.5, 5.2, 6.2], 9: [0.6, 2.2, 3.5, 4.6, 5.6], 10: [0.1, 1.0, 2.8]}
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        os.makedirs("stills", exist_ok=True)
        only = [int(a) for a in sys.argv[2:]] or list(STILLS)
        for i in only:
            for t in STILLS[i]: cv2.imwrite(f"stills/s{i}_{t}.png", cv2.cvtColor(frame(i, t), cv2.COLOR_RGB2BGR))
    else:
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS),
            "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "stumm.mp4"], stdin=subprocess.PIPE)
        for i in range(1, NS + 1):
            for f in range(int(FPS * DUR[i - 1])):
                proc.stdin.write(frame(i, (f / FPS - A0) * K).tobytes())
        proc.stdin.close(); proc.wait(); print("fertig", sum(DUR))
