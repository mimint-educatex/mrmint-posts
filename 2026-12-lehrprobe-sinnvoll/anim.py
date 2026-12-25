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
# ================= Lehrprobe sinnvoll: Szenen =================
BROWN = (90, 55, 20)
TINT_MINT = (214, 240, 236); TINT_GOLD = (255, 238, 190); TINT_BLUE = (208, 226, 238)
def face(L, cx, cy, r, kind="happy"):
    cv2.circle(L, (cx, cy), r, GOLD, -1, AA); cv2.circle(L, (cx, cy), r, GOLDD, max(r // 12, 2), AA)
    th = max(r // 10, 3)
    for sg in (-1, 1):
        ex, ey = cx + sg * int(r * 0.36), cy - int(r * 0.18)
        if kind == "relaxed": cv2.ellipse(L, (ex, ey + 2), (int(r * 0.15), int(r * 0.1)), 0, 200, 340, BROWN, th, AA)
        else: cv2.circle(L, (ex, ey), max(int(r * 0.1), 3), BROWN, -1, AA)
    if kind == "happy": cv2.ellipse(L, (cx, cy + int(r * 0.08)), (int(r * 0.52), int(r * 0.5)), 0, 0, 180, BROWN, -1, AA)
    elif kind == "relaxed": cv2.ellipse(L, (cx, cy + int(r * 0.12)), (int(r * 0.45), int(r * 0.3)), 0, 20, 160, BROWN, th, AA)
    else: cv2.line(L, (cx - int(r * 0.42), cy + int(r * 0.4)), (cx + int(r * 0.42), cy + int(r * 0.4)), BROWN, th, AA)
def fperson(L, cx, cy, s, col, kind=None):
    # Figur: Koerper Schultern, Kopf Kreis; mit kind wird der Kopf zum Smiley
    cv2.ellipse(L, (cx, cy + int(s * 0.55)), (int(s * 0.8), int(s * 0.75)), 0, 180, 360, col, -1, AA)
    if kind is None: cv2.circle(L, (cx, cy - int(s * 0.9)), int(s * 0.45), col, -1, AA)
    else: face(L, cx, cy - int(s * 0.9), int(s * 0.5), kind)
def folder(L, cx, cy, w, h, fillc, line, th=5, mark=True):
    x0, y0, x1, y1 = cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2
    rrect(L, x0, y0 - int(h * 0.08), x0 + int(w * 0.42), y0 + 24, 10, fill=fillc, line=line, th=th)
    rrect(L, x0, y0, x1, y1, 14, fill=fillc, line=line, th=th)
    if mark:
        rrect(L, x0 + int(w * 0.16), y0 + int(h * 0.2), x1 - int(w * 0.16), y0 + int(h * 0.36), 8, fill=WHITE, line=None)
        cv2.line(L, (x0 + int(w * 0.24), y0 + int(h * 0.28)), (x1 - int(w * 0.3), y0 + int(h * 0.28)), line, max(th - 1, 3), AA)
def fill_rr(L, x0, y0, x1, y1, r, col, p):
    m = np.zeros(L.shape[:2], np.uint8); cv2.fillPoly(m, [rpts(x0, y0, x1, y1, r)], 255)
    m[:, int(x0 + (x1 - x0) * min(max(p, 0), 1)):] = 0; L[m > 0] = col
def staro(L, cx, cy, r, col=GOLD):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    P = np.array(pts, np.int32); cv2.fillPoly(L, [P], col, AA); cv2.polylines(L, [P], True, GOLDD, 6, AA)
def puzzle(L, cx, cy, s, col, line=GOLDD):
    h = s // 2
    cv2.rectangle(L, (cx - h, cy - h), (cx + h, cy + h), col, -1, AA)
    cv2.circle(L, (cx + h, cy), int(s * 0.2), col, -1, AA); cv2.circle(L, (cx, cy - h), int(s * 0.2), col, -1, AA)
    cv2.circle(L, (cx - h, cy), int(s * 0.2), WHITE, -1, AA)
    cv2.rectangle(L, (cx - h, cy - h), (cx + h, cy + h), line, 4, AA)
    cv2.circle(L, (cx + h, cy), int(s * 0.2), line, 4, AA); cv2.circle(L, (cx, cy - h), int(s * 0.2), line, 4, AA)
    cv2.rectangle(L, (cx - h + 3, cy - h + 3), (cx + h - 3, cy + h - 3), col, -1)
    cv2.circle(L, (cx + h, cy), int(s * 0.2) - 3, col, -1, AA); cv2.circle(L, (cx, cy - h), int(s * 0.2) - 3, col, -1, AA)
    cv2.circle(L, (cx - h, cy), int(s * 0.2), WHITE, -1, AA); cv2.circle(L, (cx - h, cy), int(s * 0.2), line, 4, AA)
    cv2.rectangle(L, (cx - h + 5, cy - h + 5), (cx - h + 6, cy + h - 5), col, -1)
def scissors(L, cx, cy, s, op):
    a = math.radians(6 + 20 * op)
    for sg in (-1, 1):
        tip = (int(cx + s * math.cos(a)), int(cy + sg * s * math.sin(a)))
        rg = (int(cx - 0.62 * s * math.cos(a * 1.6)), int(cy - sg * 0.62 * s * math.sin(a * 1.6) - sg * 0.12 * s))
        cv2.line(L, (cx, cy), tip, GREY, 16, AA); cv2.line(L, (cx, cy), tip, INK, 5, AA)
        cv2.line(L, (cx, cy), rg, INK, 11, AA)
        cv2.circle(L, rg, int(s * 0.2), WHITE, -1, AA); cv2.circle(L, rg, int(s * 0.2), MINT, 11, AA)
    cv2.circle(L, (cx, cy), 10, INK, -1, AA)
def basket(L, cx, cy, w, h, col=(176, 128, 70)):
    top = cy - h // 2; bot = cy + h // 2; tw = w // 2; bw = int(w * 0.36)
    P = np.array([(cx - tw, top), (cx + tw, top), (cx + bw, bot), (cx - bw, bot)], np.int32)
    return P
def draw_basket_back(L, cx, cy, w, h):
    top = cy - h // 2; tw = w // 2
    cv2.ellipse(L, (cx, top), (tw, 26), 0, 0, 360, (120, 84, 44), -1, AA)
def draw_basket_front(L, cx, cy, w, h):
    top = cy - h // 2; bot = cy + h // 2; tw = w // 2; bw = int(w * 0.36)
    P = basket(L, cx, cy, w, h); cv2.fillPoly(L, [P], (190, 140, 78), AA)
    for k in range(1, 5):
        yy = top + k * h // 5; xx = int(lerp(tw, bw, k / 5))
        cv2.line(L, (cx - xx, yy), (cx + xx, yy), (130, 90, 46), 5, AA)
    for k in range(-3, 4):
        cv2.line(L, (cx + k * tw // 4, top), (cx + int(k * bw / 4), bot), (130, 90, 46), 4, AA)
    cv2.polylines(L, [P], True, (96, 66, 34), 6, AA)
    cv2.ellipse(L, (cx, top), (tw, 26), 0, 0, 180, (96, 66, 34), 6, AA)
def bounce(p): return math.sin(math.pi * min(max(p, 0), 1))
def backease(t):
    t = min(max(t, 0), 1); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2

def s1(L):
    bg = DG
    ts = T(1, "realitätsfern."); tt = T(1, "Trotzdem"); tn = T(1, "Sinn.")
    R = np.empty_like(L); R[:] = bg
    cv2.rectangle(R, (100, 440), (980, 1050), (22, 92, 76), -1, AA)
    rrect(R, 240, 495, 840, 695, 16, fill=(30, 110, 92), line=WHITE, th=8)
    cv2.line(R, (300, 565), (580, 565), (170, 215, 205), 7, AA); cv2.line(R, (300, 620), (470, 620), (170, 215, 205), 7, AA)
    rrect(R, 300, 765, 580, 855, 12, fill=MINT, line=WHITE, th=6)
    cv2.line(R, (325, 792), (555, 792), WHITE, 6, AA)
    for r_ in range(2):
        for c_ in range(3):
            x = 150 + c_ * 270; y = 905 + r_ * 80
            rrect(R, x, y, x + 190, y + 62, 10, fill=bg, line=MINT, th=7)
    cv2.rectangle(R, (100, 440), (980, 1050), MINT, 16, AA)
    pg = pop(tn, 0.5)
    if pg > 0: cv2.rectangle(R, (100, 440), (980, 1050), fade(GOLD, bg, pg), 26, AA)
    dt = TA - tn
    ang = 1.4 * math.sin(TA * 3.0) * (1 - ease((TA - ts) / 0.3))
    ang += -9 * ease((TA - ts) / 0.55) * (1 - ease((TA - tn) / 0.35))
    if dt > 0: ang += 3.2 * math.sin(14 * dt) * math.exp(-5 * dt)
    M = cv2.getRotationMatrix2D((540, 745), ang, 1.0)
    R = cv2.warpAffine(R, M, (W, H), flags=cv2.INTER_CUBIC, borderValue=bg)
    L[150:1130] = R[150:1130]
    if pg > 0:
        for (x, y) in [(100, 440), (980, 440), (100, 1050), (980, 1050)]:
            px, py = tr(540, 745, -ang, x - 540, y - 745)
            sparks(L, int(px), int(py), 26, GOLD, 6, pg * (1 - 0.6 * ease((dt - 0.5) / 0.6)), rot=0.4)
    lab(540, 285, "Lehrprobe", 118, WHITE, 1, bg=bg, h=True)
    return L

def s2(L):
    tal = T(2, "Alltagsstunden"); tw = T(2, "wechseln"); tl = T(2, "Lehrproben")
    lab(540, 330, "Alltag / Probe", 104, DG, pop(T(2, "Referendariat") - 0.1, 0.4), h=True)
    n = 7; bw = 116; gap = 16; x0 = 86; y0 = 580; bh = 250; star_i = 3
    pw = pop(tw - 0.05, 0.4)
    if pw > 0:
        c = fade(MINT, WHITE, pw)
        arrow(L, (390, 470), (690, 470), c, 10, 30); arrow(L, (690, 525), (390, 525), c, 10, 30)
    cv2.line(L, (80, 920), (1000, 920), GREYL, 8, AA)
    k = 0
    for i in range(n):
        x = x0 + i * (bw + gap)
        if i == star_i:
            ps = pop(tl, 0.45); ps2 = 1 + 0.25 * bounce(ps) if ps < 1 else 1
            rrect(L, x, y0, x + bw, y0 + bh, 16, fill=None, line=fade(GOLD, WHITE, 0.6), th=5)
            if ps > 0:
                rrect(L, x, y0, x + bw, y0 + bh, 16, fill=fade(TINT_GOLD, WHITE, ps), line=GOLDD, th=6)
                staro(L, x + bw // 2, y0 + bh // 2 + 4, int(105 * min(ps, 1) * ps2))
                sparks(L, x + bw // 2, y0 + bh // 2, 140, GOLD, 10, ps * (1 - 0.5 * ease((TA - tl - 0.6) / 0.6)), rot=0.3 + 0.3 * TA)
        else:
            p = ease((TA - tal - 0.14 * k) / 0.45); k += 1
            rrect(L, x, y0, x + bw, y0 + bh, 16, fill=None, line=GREYL, th=4)
            if p > 0:
                ox = int(-(1 - p) * 70); oy = int((1 - p) * 250)
                rrect(L, x + ox, y0 + oy, x + bw + ox, y0 + bh + oy, 16, fill=GREYL, line=GREY, th=5)
                for q_ in range(3): cv2.line(L, (x + ox + 24, y0 + oy + 56 + q_ * 44), (x + ox + bw - 24 - (q_ % 2) * 24, y0 + oy + 56 + q_ * 44), GREY, 7, AA)
    return L

def s3(L):
    tz = T(3, "zehn"); tm = T(3, "selbst")
    lab(540, 300, "10 bis 20 Std", 108, DG, pop(tz - 0.4, 0.4), h=True)
    ov = L.copy(); cv2.fillPoly(ov, [np.array([(740, 700), (830, 700), (900, 900), (330, 900)], np.int32)], GOLD, AA)
    L[:] = cv2.addWeighted(ov, 0.16, L, 0.84, 0)
    cv2.line(L, (930, 900), (930, 800), INK, 14, AA); cv2.line(L, (930, 800), (820, 700), INK, 14, AA)
    shade = np.array([(730, 690), (850, 690), (880, 750), (700, 750)], np.int32)
    cv2.fillPoly(L, [shade], GOLD, AA); cv2.polylines(L, [shade], True, GOLDD, 5, AA)
    fperson(L, 230, 866, 130, MINT)
    n = 3 + 11 * ease((TA - tz) / 1.1)
    base = 900; cx = 560
    for k in range(int(math.ceil(n))):
        f = min(n - k, 1)
        yy = base - (k + 1) * 26
        ox = (k % 3 - 1) * 10
        if f < 1: yy += int((1 - f) * 50)
        rrect(L, cx - 150 + ox, yy, cx + 150 + ox, yy + 26, 5, fill=PAPER, line=INK, th=4)
        cv2.line(L, (cx - 110 + ox, yy + 13), (cx + 40 + ox, yy + 13), GREYL, 4, AA)
    top = base - int(math.ceil(n)) * 26
    pp = pop(tm - 0.1, 0.5)
    if pp > 0:
        px = int(lerp(980, 570, pp)); py = int(lerp(top - 140, top - 26, pp)); a = -12
        rpoly(L, px, py, 210, 26, a, GOLD, GOLDD, 5)
        P = np.array([tr(px, py, a, -105, -13), tr(px, py, a, -105, 13), tr(px, py, a, -150, 0)], np.int32); cv2.fillPoly(L, [P], INK, AA)
        rpoly(L, *tr(px, py, a, 85, 0), 40, 26, a, MINT, None)
    rrect(L, 60, 900, 1020, 950, 10, fill=DG, line=INK, th=4)
    cv2.rectangle(L, (110, 950), (146, 1085), DG, -1); cv2.rectangle(L, (934, 950), (970, 1085), DG, -1)
    return L

def s4(L):
    tn = T(4, "nicht"); te = T(4, "erwartet")
    lab(540, 255, "Alltag", 118, DG, pop(T(4, "Alltag") - 0.1, 0.4), h=True)
    cx, cy, r = 290, 520, 195
    pc = pop(0.0, 0.01)
    cv2.circle(L, (cx, cy), r, WHITE, -1, AA)
    for k in range(2):
        pk = pop(T(4, "Alltag") + 0.1 + 0.25 * k, 0.4)
        if pk > 0:
            a0 = -90 + 30 * k
            cv2.ellipse(L, (cx, cy), (int((r - 10) * pk), int((r - 10) * pk)), 0, a0, a0 + 30, MINT, -1, AA)
    clock(L, cx, cy, r, -90 + (TA * 40) % 360, -60 + TA * 4, INK, 9)
    q = ease((TA - tn) / 0.4)
    col = fade(RED, GREY, q)
    ccx, ccy, cr = 780, 520, 160
    cv2.circle(L, (ccx, ccy), cr, col, 14, AA)
    cross(L, ccx, ccy, 70, 1.0, 20, col)
    pe = pop(te, 0.45)
    if pe > 0:
        s = int(125 * pe)
        fperson(L, 540, 960, max(s, 8), MINT, "relaxed")
        if pe > 0.9: sparks(L, 540, 960 - int(0.9 * s), int(s * 0.62), GOLD, 8, 1.0, rot=0.3)
    return L

def s5(L):
    tk = T(5, "kannst"); tb = T(5, "Bestmögliche")
    lab(540, 190, "Bestes", 100, DG, pop(0.0, 0.01), h=True)
    rrect(L, 110, 270, 970, 680, 22, fill=DG, line=INK, th=10)
    cv2.line(L, (170, 345), (480, 345), (170, 215, 205), 8, AA); cv2.line(L, (170, 400), (370, 400), (170, 215, 205), 8, AA)
    rrect(L, 170, 505, 910, 605, 50, fill=(30, 100, 82), line=(200, 215, 210), th=6)
    p = ease((TA - tb) / 1.0)
    if p > 0: fill_rr(L, 170, 505, 910, 605, 50, GOLD, p)
    rrect(L, 170, 505, 910, 605, 50, fill=None, line=(200, 215, 210), th=6)
    if p >= 0.999: sparks(L, 910, 555, 70, GOLD, 8, 1.0, rot=0.5 + TA)
    # Pruefer links mit Klemmbrett
    pp = pop(T(5, "Prüfer") - 0.1, 0.4)
    if pp > 0:
        person(L, 270, 985, int(135 * pp), DG)
        rpoly(L, 400, 990, 130, 170, -8, PAPER, INK, 6)
        rpoly(L, 400, 910, 64, 24, -8, GOLD, GOLDD, 4)
        for k in range(3): cv2.line(L, (350, 960 + k * 32), (445, 954 + k * 32), GREYL, 6, AA)
        pc = ease((TA - tk) / 0.4)
        if pc > 0: check(L, 410, 1010, 54, MINT, 10, pc)
    person(L, 760, 985, 135, MINT)
    ps = pop(tk, 0.4)
    if ps > 0: face(L, 760, 752, int(56 * ps), "happy")
    return L

def s6(L):
    te = T(6, "eigener"); ta = T(6, "Abschlussprüfung.")
    lab(540, 270, "Prüfung", 110, DG, pop(T(6, "Beurteilung") - 0.1, 0.4), h=True)
    for k, x in enumerate([150, 345, 735, 930]):
        p = pop(0.0 + 0.12 * k, 0.4)
        if p > 0: folder(L, x, 520, 170, 220, fade(GREYL, WHITE, p), fade(GREY, WHITE, p), 5)
    pg = pop(T(6, "Unterrichtspraxis") - 0.2, 0.4)
    m = ease((TA - te) / 0.7)
    cy_ = lerp(520, 800, m); sc = lerp(1.0, 2.0, m)
    if pg > 0:
        folder(L, 540, int(cy_ + 6 * math.sin(TA * 3) * (1 - m)), int(170 * sc), int(220 * sc), fade(GOLD, WHITE, pg), GOLDD, 6)
    pc = (TA - ta + 0.05) / 0.5
    if pc > 0:
        cv2.circle(L, (540, 850), 105, WHITE, -1, AA); cv2.circle(L, (540, 850), 105, MINT, 8, AA)
        check(L, 535, 850, 130, MINT, 22, min(pc, 1))
    return L

STEP_X = [190, 400, 610, 820, 960]
def s7(L):
    tw_ = T(7, "Wer"); te_ = T(7, "einmal"); tr_ = T(7, "richtig"); tg = T(7, "gemacht"); th = T(7, "hat,"); tl = T(7, "weniger")
    lab(540, 215, "Einmal können", 108, DG, pop(T(7, "Einordnung:") - 0.1, 0.4), h=True)
    fl = ease((TA - tl) / 0.9)
    hh = lerp(175, 60, fl); base = 1040
    for k in range(3):
        p = pop(0.1 + 0.28 * k, 0.4)
        if p > 0:
            xa, xb = STEP_X[k], (STEP_X[k + 1] if k < 2 else 960)
            topy = base - int(hh * (k + 1) * p)
            rrect(L, xa, topy, xb, base + 20, 6, fill=TINT_MINT, line=MINT, th=7)
            cv2.rectangle(L, (xa + 4, topy + 4), (xb - 4, topy + 18), MINT, -1)
    # Figur-Pfad
    s = lerp(100, 62, fl)
    cxs = [100, 295, 505, 790]; ys = [base, base - hh, base - 2 * hh, base - 3 * hh]
    times = [tw_ + 0.0, te_ + 0.0, tr_ + 0.0, tg + 0.0]; dur = [0.35, 0.3, 0.25, 0.35]
    x, y = cxs[0], ys[0]
    for k in range(3):
        f = ease((TA - times[k]) / dur[k])
        if f > 0:
            x = lerp(cxs[k], cxs[k + 1], f); y = lerp(ys[k], ys[k + 1], f) - 80 * bounce(f)
        if f >= 1: x, y = cxs[k + 1], ys[k + 1]
    fl_kind = None
    if TA > th: fl_kind = "happy"
    if TA > tl: fl_kind = "relaxed"
    fperson(L, int(x), int(y - 0.55 * s), int(s), MINT, fl_kind)
    if TA > th and TA < tl + 0.4:
        sparks(L, int(x), int(y - 0.55 * s - 0.9 * s), int(0.5 * s + 14), GOLD, 8, pop(th, 0.3), rot=0.2)
    return L

def s8(L):
    tsp = T(8, "speckt"); tpi = T(8, "pickt"); tse = T(8, "sich"); tel = T(8, "einzelne")
    lab(540, 215, "Abspecken", 110, DG, pop(0.0, 0.01), h=True)
    sh = ease((TA - tsp) / 0.9)
    sc = lerp(1.0, 0.62, sh); mx, my = 360, 520
    w, h = int(600 * sc), int(440 * sc)
    pg = pop(0.0, 0.01)
    # abgeschnittene Streifen laufen nach links hinaus
    fo = (TA - tsp - 0.55) / 0.7
    if 0 < fo < 1.2:
        for k, dy in enumerate([-0.35, 0.0, 0.35]):
            f = ease((TA - tsp - 0.3 - 0.12 * k) / 0.7)
            if 0 < f:
                xx = int(mx - 300 * 0.62 - 120 - f * 700); yy = int(my + dy * 440 * 0.62)
                rpoly(L, xx, yy, 120, 60, -10 + 5 * k, GOLD, GOLDD, 4)
    rrect(L, mx - w // 2, my - h // 2, mx + w // 2, my + h // 2, 22, fill=GOLD, line=GOLDD, th=7)
    for k in range(4): cv2.line(L, (mx - w // 2 + int(36 * sc), my - h // 2 + int((50 + k * 48) * sc)), (mx + w // 2 - int((40 + (k % 2) * 80) * sc), my - h // 2 + int((50 + k * 48) * sc)), GOLDD, 6, AA)
    # Puzzle-Teile
    rel = [(-150, 85), (120, 95)]; tjump = [tpi, tse + 0.1]
    bx, by = 800, 860
    draw_basket_back(L, bx, by, 300, 190)
    n_in = 0; fly = []
    for k, (rx, ry) in enumerate(rel):
        sx, sy = mx + rx * sc, my + ry * sc
        col = [MINT, TINT_BLUE][k]; col = [(120, 200, 190), (255, 244, 210)][k]
        f = (TA - tjump[k]) / 0.55
        ps = int(110 * sc)
        if f <= 0: fly.append((int(sx), int(sy), ps, col))
        elif f < 1:
            qx, qy = bez((sx, sy), ((sx + bx) / 2, min(sy, by) - 260), (bx - 45 + 90 * k, by - 105), ease(f))
            fly.append((int(qx), int(qy), int(lerp(ps, 80, ease(f))), col))
        else:
            fly.append((bx - 45 + 90 * k, by - 108 + int(5 * math.sin(TA * 4 + k)), 80, col))
    draw_basket_front(L, bx, by, 300, 190)
    for (a_, b_, c_, d_) in fly: puzzle(L, a_, b_, c_, d_)
    # Schere
    ps_ = pop(tsp - 0.3, 0.3) * (1 - pop(T(8, "ab") + 0.1, 0.3))
    if ps_ > 0.02:
        scx = int(mx + 300 * sc + 30 - 110 * ((TA - tsp) / 1.0)); scy = int(my - 220 * sc - 60 + 100 * ((TA - tsp) / 1.0))
        scissors(L, scx, scy, 150, 0.5 + 0.5 * math.sin(TA * 18))
    return L

def wob(L, drawfn, cx, cy, ang):
    tmp = np.full_like(L, 255); drawfn(tmp)
    M = cv2.getRotationMatrix2D((cx, cy), ang, 1.0)
    tmp = cv2.warpAffine(tmp, M, (W, H), flags=cv2.INTER_CUBIC, borderValue=(255, 255, 255))
    m = np.any(tmp < 252, axis=2); L[m] = tmp[m]
def s9(L):
    tw = T(9, "weiß")
    def left(t):
        bubble(t, 40, 280, 460, 560, 260, TINT_MINT, DG)
        t[:] = text(t, [(250, 420, "Ja", HEAD(150), DG, "mm")])
    def right(t):
        bubble(t, 620, 660, 1040, 940, 800, TINT_BLUE, DG)
        t[:] = text(t, [(830, 800, "Nein", HEAD(150), DG, "mm")])
    dt = TA - tw; seg = int(max(dt, 0) / 0.55); fr = (max(dt, 0) - seg * 0.55) / 0.55
    env = math.sin(math.pi * fr) if dt > 0 and dt < 1.5 else 0
    al = 8 * math.sin(26 * max(dt, 0)) * env if seg % 2 == 0 else 0
    ar = 8 * math.sin(26 * max(dt, 0)) * env if seg % 2 == 1 else 0
    pj = pop(T(9, "Ob") + 0.1, 0.4); pn = pop(T(9, "diesem") - 0.1, 0.4)
    if pj > 0:
        if pj < 0.98 or True: wob(L, left, 250, 420, al + (1 - pj) * -12)
    if pn > 0: wob(L, right, 830, 800, ar + (1 - pn) * 12)
    pq = pop(T(9, "Ausmaß") - 0.2, 0.45)
    if pq > 0: TXT.append((540, 610 + int(10 * math.sin(TA * 4)), "?", HEAD(int(300 * min(pq, 1.1))), fade(GOLD, WHITE, pq), "mm"))
    return L

def s10(L):
    bg = DG
    lab(540, 255, "Und bei dir?", 112, WHITE, 1, bg=bg, h=True)
    p0 = ease((TA + 0.3) / 0.5)
    oy = int((1 - p0) * 30)
    rrect(L, 110, 400 - oy, 970, 880 - oy, 56, fill=MINT)
    cv2.fillPoly(L, [np.array([(190, 876 - oy), (310, 876 - oy), (210, 980 - oy)], np.int32)], MINT, AA)
    pl = pop(T(10, "Hat"), 0.45); pn = pop(T(10, "groß?") - 0.15, 0.45)
    if pl > 0: face(L, 330, 590 - oy + int(6 * math.sin(TA * 4)), int(105 * pl), "happy")
    if pn > 0: face(L, 750, 590 - oy, int(105 * pn), "neutral")
    cv2.line(L, (190, 780 - oy), (890, 780 - oy), WHITE, 8, AA)
    if int(TA * 2.2) % 2 == 0: cv2.line(L, (200, 745 - oy), (200, 790 - oy), WHITE, 6, AA)
    person(L, 130, 1060, 60, WHITE)
    return L
SCENES = {1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10}
PATH = {3: [(3.4, 1.0, 540, 675), (4.5, 1.5, 560, 660), (6.3, 1.6, 580, 660), (7.3, 1.0, 540, 675)],
        6: [(2.3, 1.0, 540, 675), (3.3, 1.5, 540, 650), (4.4, 1.5, 540, 650), (5.1, 1.0, 540, 675)],
        8: [(2.7, 1.0, 540, 675), (3.5, 1.5, 790, 780), (4.4, 1.6, 790, 810), (5.2, 1.0, 540, 675)]}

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
        pts = {1: [0.2, 1.8, 4.2], 2: [0.6, 3.0, 4.4, 5.8], 3: [1.0, 3.0, 5.0, 6.8], 4: [0.6, 1.5, 3.4], 5: [0.6, 2.0, 3.5, 5.0], 6: [0.6, 1.8, 3.5, 4.6], 7: [0.6, 1.8, 2.8, 5.2], 8: [0.4, 1.3, 2.8, 4.0], 9: [0.8, 1.8, 3.6], 10: [0.2, 2.0, 5.2]}
        for i, tl in pts.items():
            for t in tl: cv2.imwrite(f"stills/s{i}_{t}.png", cv2.cvtColor(frame(i, t), cv2.COLOR_RGB2BGR))
    else:
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS),
            "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "stumm.mp4"], stdin=subprocess.PIPE)
        for i in range(1, NS + 1):
            for f in range(int(FPS * DUR[i - 1])):
                proc.stdin.write(frame(i, (f / FPS - A0) * K).tobytes())
        proc.stdin.close(); proc.wait(); print("fertig", sum(DUR))
