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

# ================= Lehrwerk nutzen und Checkliste: Szenen =================
LAB = []
BW = [(8.47,49.50),(8.65,49.58),(8.85,49.55),(9.10,49.60),(9.30,49.70),(9.50,49.79),(9.60,49.65),(9.80,49.55),(9.95,49.45),(10.20,49.35),(10.35,49.25),(10.40,49.10),(10.25,49.00),(10.10,48.95),(10.40,48.78),(10.45,48.60),(10.30,48.48),(10.10,48.40),(10.15,48.20),(10.15,47.95),(10.05,47.75),(9.85,47.60),(9.68,47.55),(9.45,47.62),(9.20,47.68),(8.95,47.70),(8.70,47.68),(8.40,47.62),(8.10,47.58),(7.75,47.55),(7.58,47.57),(7.55,47.80),(7.58,48.00),(7.68,48.30),(7.80,48.55),(8.00,48.78),(8.20,48.97),(8.30,49.05),(8.38,49.25),(8.40,49.40)]
REDL = (235, 95, 85)
GOLDL = (255, 236, 170)
def lab_(s, col=DG, p=1.0, y=262, size=120):
    LAB.append((s, col, p, y, size))
def person2(L, cx, cy, s, col, nod=0, face=None):
    hx, hy = cx, cy - int(s * 0.9) + int(nod); r = int(s * 0.45)
    cv2.circle(L, (hx, hy), r, col, -1, AA)
    cv2.ellipse(L, (cx, cy + int(s * 0.55)), (int(s * 0.8), int(s * 0.75)), 0, 180, 360, col, -1, AA)
    if face == "stress":
        for sg in (-1, 1):
            cv2.circle(L, (hx + sg * int(r * 0.38), hy - int(r * 0.08)), max(int(r * 0.13), 2), WHITE, -1, AA)
            cv2.line(L, (hx + sg * int(r * 0.66), hy - int(r * (0.50 if sg < 0 else 0.30))), (hx + sg * int(r * 0.16), hy - int(r * (0.30 if sg < 0 else 0.50))), WHITE, max(int(r * 0.09), 2), AA)
        pts = [(hx + int(r * (-0.45 + 0.9 * k / 12)), hy + int(r * 0.5 + r * 0.09 * math.sin(k * 1.6))) for k in range(13)]
        cv2.polylines(L, [np.array(pts, np.int32)], False, WHITE, max(int(r * 0.09), 2), AA)
    elif face == "calm":
        for sg in (-1, 1): cv2.circle(L, (hx + sg * int(r * 0.38), hy - int(r * 0.08)), max(int(r * 0.12), 2), WHITE, -1, AA)
        cv2.ellipse(L, (hx, hy + int(r * 0.2)), (int(r * 0.4), int(r * 0.3)), 0, 20, 160, WHITE, max(int(r * 0.09), 2), AA)
def drop(L, cx, cy, r, col=(150, 205, 235)):
    cv2.circle(L, (cx, cy + r // 2), r, col, -1, AA)
    cv2.fillPoly(L, [np.array([(cx - int(r * 0.86), cy + r // 2 - int(r * 0.5)), (cx + int(r * 0.86), cy + r // 2 - int(r * 0.5)), (cx, cy - int(r * 1.4))], np.int32)], col, AA)
def rsheet(L, cx, cy, w, h, ang, fill=PAPER, line=INK, lines=True, lcol=GREY, th=4):
    rpoly(L, cx, cy, w, h, ang, fill, line, th)
    if lines:
        for k in range(4):
            y = -h / 2 + 70 + k * (h - 120) / 3
            a = tr(cx, cy, ang, -w / 2 + 40, y); b = tr(cx, cy, ang, w / 2 - 40 - (k % 2) * 70, y)
            cv2.line(L, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), lcol, 7, AA)
def pencil(L, cx, cy, ang, ln=250):
    rpoly(L, cx, cy, ln, 34, ang, GOLD, INK, 4)
    p1 = tr(cx, cy, ang, -ln / 2, -17); p2 = tr(cx, cy, ang, -ln / 2, 17); p3 = tr(cx, cy, ang, -ln / 2 - 52, 0)
    cv2.fillPoly(L, [np.array([p1, p2, p3], np.int32)], (240, 214, 170), AA); cv2.polylines(L, [np.array([p1, p2, p3], np.int32)], True, INK, 4, AA)
    q = tr(cx, cy, ang, -ln / 2 - 52, 0); q2 = tr(cx, cy, ang, -ln / 2 - 36, 0)
    cv2.line(L, (int(q[0]), int(q[1])), (int(q2[0]), int(q2[1])), INK, 10, AA)
    rpoly(L, *tr(cx, cy, ang, ln / 2 - 14, 0), 30, 34, ang, (232, 150, 140), INK, 4)
def poly_line(L, pts, col, th, closed=False):
    cv2.polylines(L, [np.array(pts, np.int32)], closed, col, th, AA)
def lens2(L, cx, cy, r, glass=True):
    if glass:
        ov = L.copy(); cv2.circle(ov, (cx, cy), r, (255, 255, 255), -1, AA); L[:] = cv2.addWeighted(ov, 0.45, L, 0.55, 0)
    cv2.circle(L, (cx, cy), r, INK, 11, AA)
    cv2.line(L, (cx + int(r * 0.72), cy + int(r * 0.72)), (cx + int(r * 1.6), cy + int(r * 1.6)), INK, 24, AA)
def dashed_rect(L, x0, y0, x1, y1, col, th=7, dash=26, gap=18, off=0):
    for (a, b) in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        ln = math.dist(a, b); ux, uy = (b[0] - a[0]) / ln, (b[1] - a[1]) / ln; d = -off % (dash + gap) - (dash + gap)
        while d < ln:
            s0, e0 = max(d, 0), min(d + dash, ln)
            if e0 > s0: cv2.line(L, (int(a[0] + ux * s0), int(a[1] + uy * s0)), (int(a[0] + ux * e0), int(a[1] + uy * e0)), col, th, AA)
            d += dash + gap
def gold_check(L, cx, cy, s, p):
    if p <= 0: return
    check(L, cx, cy, s, GOLDD, int(s * 0.30), p); check(L, cx, cy, s, GOLD, int(s * 0.20), p)
def seal(L, cx, cy, r, p=1.0):
    pts = []
    for k in range(48):
        a = k * 2 * math.pi / 48; rr = r * (1.0 if k % 2 == 0 else 0.9); pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    cv2.fillPoly(L, [np.array(pts, np.int32)], GOLD, AA); cv2.polylines(L, [np.array(pts, np.int32)], True, GOLDD, 5, AA)
    cv2.circle(L, (cx, cy), int(r * 0.72), GOLDD, 5, AA)
    check(L, cx, cy, r * 0.8, DG, max(int(r * 0.14), 4), p)
def ibook(L, cx, cy, w, h, col=MINT, ang=0):
    rpoly(L, cx, cy, w, h, ang, col, INK, 4)
    rpoly(L, *tr(cx, cy, ang, -w / 2 + 14, 0), 16, h - 8, ang, DG, None)
    for k in range(2):
        a = tr(cx, cy, ang, -w / 4, -h / 6 + k * h / 4); b = tr(cx, cy, ang, w / 3, -h / 6 + k * h / 4)
        cv2.line(L, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), WHITE, 5, AA)
def key(L, cx, cy, ang, ln=170):
    c = tr(cx, cy, ang, -ln / 2 + 36, 0)
    cv2.circle(L, (int(c[0]), int(c[1])), 40, GOLD, -1, AA); cv2.circle(L, (int(c[0]), int(c[1])), 40, GOLDD, 6, AA)
    cv2.circle(L, (int(c[0]), int(c[1])), 15, WHITE, -1, AA)
    rpoly(L, *tr(cx, cy, ang, 16, 0), ln - 70, 20, ang, GOLD, GOLDD, 5)
    for dx in (ln / 2 - 18, ln / 2 - 54): rpoly(L, *tr(cx, cy, ang, dx, 20), 18, 36, ang, GOLD, GOLDD, 5)
def bolt(L, cx, cy, s, col=GOLD):
    pts = [(cx + 0.15 * s, cy - s), (cx - 0.55 * s, cy + 0.1 * s), (cx - 0.05 * s, cy + 0.1 * s), (cx - 0.2 * s, cy + s), (cx + 0.6 * s, cy - 0.2 * s), (cx + 0.05 * s, cy - 0.2 * s)]
    P = np.array(pts, np.int32); cv2.fillPoly(L, [P], col, AA); cv2.polylines(L, [P], True, GOLDD, 5, AA)

def s1(L):
    bg = DG
    lab_("Alles?", WHITE, 1.0, 262, 130)
    x = TA + 0.45; n = min(3 + int(max(x, 0) * 2.2), 8); fr = max(x, 0) * 2.2 - int(max(x, 0) * 2.2)
    jit = [(0, 0, 0), (14, 10, 5), (-12, 6, -6), (10, -8, 3), (-8, -6, -4), (16, 4, 6), (-14, -4, -3), (8, 12, 4), (-6, 8, -5), (12, -10, 5), (-10, 2, -2)]
    cx0, cy0 = 390, 800
    for k in range(n):
        jx, jy, ja = jit[k]; oy = -k * 5
        if k == n - 1 and n > 3: oy -= int((1 - ease(fr / 0.5)) * 110)
        rsheet(L, cx0 + jx, cy0 + jy + oy, 440, 580, ja, WHITE, INK, lines=(k == n - 1), lcol=(150, 175, 168))
    pencil(L, 460 + int(90 * math.sin(TA * 5)), 780 + int(26 * math.sin(TA * 10)), -32 + 6 * math.sin(TA * 5))
    person2(L, 855, 1030, 150, MINT, face="stress")
    for k in range(3):
        a = ease(((TA * 1.3 + k * 0.33) % 1.0)); drop(L, 940 + k * 8, int(910 - 50 * a), 14, fade((150, 205, 235), bg, 1 - a))
    pc = (TA - T(1, "nicht") + 0.1) / 0.5
    if pc > 0: cross(L, cx0, cy0, 270, pc, 28, REDL)
    return L

def s2(L):
    lab_("Muss ich?", DG, pop(0.0, 0.4))
    tg = T(2, "Gefühl,"); tj = T(2, "jedes"); ts = T(2, "selbstgemacht")
    wob = 0.0; dt = TA - ts
    if 0 < dt < 1.1: wob = math.sin(dt * 26) * 22 * (1 - dt / 1.1)
    ox = int(wob); oy = int(math.cos(dt * 22) * 8 * (1 - dt / 1.1)) if 0 < dt < 1.1 else 0
    pb = pop(T(2, "Vorbereitungsdienst") + 0.2, 0.45)
    person2(L, 540, 1135, 150, MINT, face="stress" if TA > tg - 0.2 else "calm")
    if TA > tg:
        for k in range(3):
            a = ease(((TA * 1.2 + k * 0.33) % 1.0)); drop(L, 680 + k * 10, int(960 - 50 * a), 15, fade((150, 205, 235), WHITE, 1 - a))
    if pb > 0.02:
        s_ = 0.5 + 0.5 * pb
        for (cx, cy, r) in ((574, 872, 20), (556, 912, 12)):
            cv2.circle(L, (cx + ox, cy + oy), max(int(r * s_), 3), (222, 242, 238), -1, AA); cv2.circle(L, (cx + ox, cy + oy), max(int(r * s_), 3), DG, 6, AA)
        cv2.ellipse(L, (540 + ox, 620 + oy), (int(405 * s_), int(215 * s_)), 0, 0, 360, (222, 242, 238), -1, AA)
        cv2.ellipse(L, (540 + ox, 620 + oy), (int(405 * s_), int(215 * s_)), 0, 0, 360, DG, 9, AA)
        for r in range(2):
            for c in range(4):
                k = r * 4 + c; p = pop(tj + 0.13 * k, 0.3)
                if p > 0:
                    x = 330 + 140 * c + ox; y = 520 + 130 * r + oy
                    sheet(L, x - 62, y - 52 + int((1 - p) * 40), 124, 104, 1)
    return L

def book_quad(P, u, v):
    (tl, tr_, br, bl) = P
    top = (tl[0] + (tr_[0] - tl[0]) * u, tl[1] + (tr_[1] - tl[1]) * u); bot = (bl[0] + (br[0] - bl[0]) * u, bl[1] + (br[1] - bl[1]) * u)
    return (int(top[0] + (bot[0] - top[0]) * v), int(top[1] + (bot[1] - top[1]) * v))
def open_book(L, dy=0):
    lp = [(250, 615 + dy), (535, 650 + dy), (535, 872 + dy), (250, 838 + dy)]; rp = [(545, 650 + dy), (830, 615 + dy), (830, 838 + dy), (545, 872 + dy)]
    lc = [(228, 598 + dy), (540, 638 + dy), (540, 886 + dy), (228, 850 + dy)]; rc = [(540, 638 + dy), (852, 598 + dy), (852, 850 + dy), (540, 886 + dy)]
    for P in (lc, rc): cv2.fillPoly(L, [np.array(P, np.int32)], MINT, AA); cv2.polylines(L, [np.array(P, np.int32)], True, INK, 5, AA)
    for P in (lp, rp): cv2.fillPoly(L, [np.array(P, np.int32)], WHITE, AA); cv2.polylines(L, [np.array(P, np.int32)], True, INK, 4, AA)
    for P, other in ((lp, False), (rp, True)):
        for k in range(8):
            v = 0.14 + k * 0.1; u1 = 0.88 - (0.22 if k % 3 == 2 else 0)
            if other and k < 3: continue
            a = book_quad([P[0], P[1], P[2], P[3]], 0.12, v); b = book_quad(P, u1, v); cv2.line(L, a, b, GREYL if False else (176, 190, 186), 6, AA)
    img = [book_quad(rp, 0.12, 0.12), book_quad(rp, 0.88, 0.12), book_quad(rp, 0.88, 0.40), book_quad(rp, 0.12, 0.40)]
    cv2.fillPoly(L, [np.array(img, np.int32)], (214, 240, 236), AA); cv2.polylines(L, [np.array(img, np.int32)], True, MINT, 4, AA)
    c = book_quad(rp, 0.7, 0.2); cv2.circle(L, c, 22, GOLD, -1, AA)
    cv2.fillPoly(L, [np.array([book_quad(rp, 0.12, 0.40), book_quad(rp, 0.4, 0.2), book_quad(rp, 0.62, 0.40)], np.int32)], MINT, AA)
def s3(L):
    lab_("Erlaubt", DG, pop(0.0, 0.4))
    rise = int((1 - pop(0.0, 0.5)) * 160)
    rrect(L, 80, 905 + rise, 1000, 1085 + rise, 20, fill=DG, line=INK, th=5)
    rrect(L, 80, 878 + rise, 1000, 914 + rise, 12, fill=MINT, line=INK, th=5)
    open_book(L, rise)
    tv = T(3, "verpönt,")
    gold_check(L, 540, 470, 130, (TA - tv - 0.1) / 0.5)
    to = T(3, "Unterrichtsbesuch,"); tx = 5.2
    pe = ease((TA - to + 0.0) / 0.6); px = int(lerp(-190, 0, pe)) - int(ease((TA - tx) / 0.7) * 320)
    if px > -330 and TA > to - 0.1:
        nod = 0.0
        if 3.7 < TA < 5.2: nod = 15 * math.sin((TA - 3.7) * 7.5) * min((TA - 3.7) / 0.3, 1)
        ox = 135 + px
        person2(L, ox, 840, 92, PARENT, nod=nod, face="calm")
        rpoly(L, ox + 52, 812, 72, 92, -6, PAPER, INK, 4); rpoly(L, ox + 50, 764, 30, 14, -6, DG, INK, 3)
        for k in range(3): cv2.line(L, (ox + 28, 800 + k * 18), (ox + 72, 796 + k * 18), GREY, 4, AA)
    return L
PATH_S3 = [(4.6, 1.0, 540, 675), (5.9, 1.5, 540, 760), (6.9, 1.58, 540, 770), (7.37, 1.55, 540, 775)]

def puzzle_piece(L, x0, y0, w, h, fillc, tab, notch, bgc=WHITE):
    rrect(L, x0, y0, x0 + w, y0 + h, 24, fill=fillc, line=INK, th=6)
    ym = y0 + h // 2
    if tab: cv2.circle(L, (x0 + w + 14, ym), 40, fillc, -1, AA); cv2.ellipse(L, (x0 + w + 14, ym), (40, 40), 0, -90, 90, INK, 6, AA); cv2.line(L, (x0 + w, ym - 38), (x0 + w, ym + 38), fillc, 8, AA)
    if notch:
        cv2.circle(L, (x0 + 14, ym), 40, bgc, -1, AA); cv2.ellipse(L, (x0 + 14, ym), (40, 40), 0, -90, 90, INK, 6, AA)
def s4(L):
    lab_("Passt", DG, pop(0.0, 0.4))
    words = ["Klassenstufe,", "Bundesland", "Bildungsplan"]; ts = [T(4, w) for w in words]
    fin = [(105, 520), (395, 520), (685, 520)]; pw, ph = 290, 360
    pre = [(-30, -140), (0, 170), (30, -120)]
    p0 = pop(0.0, 0.5)
    snaps = []
    for k in range(3):
        sp = ease((TA - ts[k] - 0.25) / 0.4)
        snaps.append(sp)
    def draw_piece(k):
        sp = snaps[k]; bob = 14 * math.sin(TA * 2.6 + k * 2) * (1 - sp)
        dx, dy = pre[k]; ox = int(dx * (1 - sp)); oy = int(dy * (1 - sp) + bob + (1 - p0) * 200)
        gold = ease((TA - ts[k] - 0.3) / 0.25)
        fillc = tuple(int(lerp(a, b, gold)) for a, b in zip((222, 242, 238), GOLD))
        x0, y0 = fin[k][0] + ox, fin[k][1] + oy
        puzzle_piece(L, x0, y0, pw, ph, fillc, k < 2, k > 0)
        cx, cy = x0 + pw // 2 + (14 if k > 0 else 0), y0 + ph // 2
        if k == 0:
            for j, (dx2, s2_) in enumerate(((-62, 34), (62, 34), (0, 46))): person2(L, cx + dx2, cy + 30 + (0 if j < 2 else 40), s2_, DG)
        elif k == 1:
            pts = [(cx + (lo - 9.0) * 95 * 0.66, cy - (la - 48.7) * 95) for lo, la in BW]
            cv2.fillPoly(L, [np.array(pts, np.int32)], DG, AA)
        else:
            sheet(L, cx - 62, cy - 85, 124, 170, 3, DG, WHITE)
        if sp > 0.98 and TA - ts[k] - 0.55 < 0.5:
            sparks(L, x0 + pw + (14 if k < 2 else 0) - (pw if k == 2 else 0) + (0 if k < 2 else 0), y0 + ph // 2, 56, GOLDD, 8, 1.0, 0.4)
    for k in (2, 1, 0): draw_piece(k)
    gk = pop(T(4, "gemacht.") - 0.1, 0.4)
    if gk > 0: gold_check(L, 540, 1060, 150, min(gk, 1))
    return L

def bwpt(lo, la, k=320, c=(540, 752)): return (c[0] + (lo - 9.0) * k * 0.66, c[1] - (la - 48.7) * k)
def s5(L):
    lab_("Zugelassen", DG, pop(0.0, 0.4))
    tz = T(5, "zugelassen,")
    land = ease((TA - tz - 0.45) / 0.15) * (1 - ease((TA - tz - 0.6) / 0.3)); jx = int(8 * math.sin(TA * 40) * land); jy = int(10 * land)
    pts = np.array([(bwpt(*p)[0] + jx, bwpt(*p)[1] + jy) for p in BW], np.int32)
    pm = pop(0.0, 0.5)
    cv2.fillPoly(L, [pts], fade((214, 240, 236), WHITE, pm), AA); cv2.polylines(L, [pts], True, fade(DG, WHITE, pm), 9, AA)
    tb = T(5, "Schulbücher")
    for k, (bx, by, bc, an) in enumerate(((410, 700, MINT, -8), (520, 905, GOLD, 6), (700, 640, DG, 4))):
        p = pop(tb + 0.15 * k, 0.3)
        if p > 0: ibook(L, bx + jx, by + jy - int((1 - p) * 60), int(150 * (0.5 + 0.5 * p)), int(110 * (0.5 + 0.5 * p)), bc, an)
    pp = pop(T(5, "Bildungsplan") - 0.1, 0.4)
    if pp > 0:
        x = int(lerp(1100, 960, ease(pp)))
        sheet(L, x - 60, 440, 120, 170, 3, DG, WHITE)
    pr = pop(T(5, "Maßstab.") - 0.1, 0.4)
    if pr > 0:
        x = int(lerp(-80, 108, pr))
        rrect(L, x - 34, 440, x + 34, 760, 8, fill=GOLD, line=GOLDD, th=5)
        for k in range(10): cv2.line(L, (x - 34, 462 + k * 30), (x - 34 + (30 if k % 2 == 0 else 18), 462 + k * 30), GOLDD, 4, AA)
    ps = (TA - tz + 0.0) / 0.45
    if ps > 0:
        e = ease(ps); sc = 1.0 + 1.0 * (1 - e)
        oy = -int((1 - e) * 260)
        if e > 0.01: seal(L, 640 + jx, 800 + jy + oy, int(115 * sc), 1.0 if e >= 1 else 0.0)
        if 1 < ps < 2.1:
            rr = 120 + int(120 * ease((TA - tz - 0.45) / 0.5)); cv2.circle(L, (640, 800), rr, fade(GOLD, WHITE, 1 - ease((TA - tz - 0.45) / 0.5)), 8, AA)
    return L

def s6(L):
    lab_("Lücke", DG, pop(0.0, 0.4))
    tg = T(6, "Grenzen"); tu = T(6, "Übungsaufgaben")
    gw = int(280 * ease((TA - tg) / 0.8)); pm = pop(0.0, 0.5)
    yy = 390 + int((1 - pm) * 120)
    for (x0, x1) in ((200 - gw // 2, 540 - gw // 2), (540 + gw // 2, 880 + gw // 2)):
        rrect(L, x0, yy, x1, yy + 250, 20, fill=(214, 240, 236), line=DG, th=6)
        for k in range(3): rrect(L, x0 + 36, yy + 50 + k * 62, x1 - 36 - (k % 2) * 40, yy + 82 + k * 62, 8, fill=MINT if k == 0 else (150, 205, 198))
        cv2.line(L, (x0 + 18, yy + 250), (x1 - 18, yy + 250), INK, 4, AA)
    if gw > 8:
        pg = pop(tu + 0.9, 0.3)
        dashed_rect(L, 540 - gw // 2 + 14, yy + 6, 540 + gw // 2 - 14, yy + 244, GOLDD if TA > tu else GREY, 7, 24, 16, int(TA * 40))
        for k in range(5):
            p = pop(tu + 0.17 * k, 0.25)
            if p > 0:
                y = yy + 50 + 36 * k + int((1 - p) * 20); x0 = 540 - 105
                cv2.circle(L, (x0, y), 9, GOLDD, -1, AA); cv2.line(L, (x0 + 30, y), (int(x0 + 30 + 170 * p) - (k % 2) * 30, y), GOLD, 12, AA)
    pf = pop(0.2, 0.5)
    person2(L, 300, 1000, 100, MINT, face="calm")
    rpoly(L, 580, 920 + int((1 - pf) * 150), 330, 230, -3, WHITE, INK, 5)
    ax, ay = 440 + int(120 * (0.5 + 0.5 * math.sin(TA * 3))), 910 + int(26 * math.sin(TA * 6))
    cv2.line(L, (350, 970), (ax, ay + 8), MINT, 20, AA); pencil(L, ax + 110, ay - 28, -48, 190)
    pa = pop(T(6, "etwa") - 0.1, 0.4)
    if pa > 0 and gw > 8: arrow(L, (580, 790), (580, 790 - 100 * pa), GOLDD, 12, 30)
    return L
PATH_S6 = [(4.4, 1.0, 540, 675), (5.5, 1.55, 540, 640), (7.0, 1.6, 540, 650), (8.2, 1.57, 540, 655)]

def s7(L):
    lab_("Erprobt", DG, pop(0.0, 0.4))
    te = T(7, "erprobt"); ts = T(7, "schaut"); tg = T(7, "genau"); tan = T(7, "an.")
    rise = int((1 - pop(0.0, 0.5)) * 300)
    for k, (dx, a) in enumerate(((-120, -10), (20, 3), (150, 12))):
        rsheet(L, 540 + dx, 560 + rise, 200, 250, a, PAPER, INK, True)
    rrect(L, 170, 625 + rise, 910, 1045 + rise, 20, fill=(236, 226, 196), line=INK, th=6)
    rrect(L, 150, 600 + rise, 930, 690 + rise, 16, fill=(214, 200, 160), line=INK, th=6)
    for x in (330, 540, 750): cv2.line(L, (x, 700 + rise), (x, 1035 + rise), (200, 184, 140), 5, AA)
    rrect(L, 470, 600 + rise, 610, 690 + rise, 8, fill=MINT, line=INK, th=4)
    ps = pop(te - 0.1, 0.35)
    if ps > 0: seal(L, 760, 850 + rise, int(100 * (0.4 + 0.6 * ps)) if ps < 1 else 100, min(ps, 1))
    if TA < ts - 0.2: lx, ly = 930, 1130 + int(6 * math.sin(TA * 3))
    elif TA < tg:
        e = ease((TA - ts + 0.2) / 0.7); lx, ly = lerp(930, 330, e), lerp(1130, 790, e)
    elif TA < tan:
        u = (TA - tg) / (tan - tg); e = 0.5 - 0.5 * math.cos(u * math.pi * 2.0)
        lx, ly = 330 + 420 * e, 790 + 40 * math.sin(u * math.pi * 4)
    else:
        e = ease((TA - tan) / 0.4); lx, ly = lerp(330, 760, e) if False else 330 + 420 * 0.5 - 0.0, 790
        lx, ly = lerp(330, 745, e), lerp(790, 835, e)
    lens2(L, int(lx), int(ly), 120)
    return L

def checkrow(L, y, hi, ticked, icon):
    if hi > 0:
        rrect(L, 160, y, 920, y + 180, 22, fill=fade((214, 240, 236), PAPER, hi), line=fade(MINT, PAPER, hi), th=5)
    else: rrect(L, 160, y, 920, y + 180, 22, fill=PAPER, line=GREYL, th=4)
    rrect(L, 200, y + 40, 300, y + 140, 16, fill=WHITE, line=INK, th=6)
    if ticked > 0: check(L, 250, y + 92, 120, MINT, 20, min(ticked, 1))
    if icon: icon(L, y)
def s8(L):
    lab_("1 und 2", DG, pop(0.0, 0.4))
    pm = pop(0.0, 0.5)
    oy = int((1 - pm) * 200)
    rrect(L, 110, 400 + oy, 970, 1110 + oy, 28, fill=PAPER, line=INK, th=6)
    rrect(L, 410, 372 + oy, 670, 440 + oy, 18, fill=DG, line=INK, th=5)
    t1 = T(8, "Klassenstufe,"); t2 = T(8, "Lernziele"); tp = T(8, "Passt"); td = T(8, "deckt"); tt = T(8, "Thema")
    def icon1(L, y):
        p = pop(t1 - 0.1, 0.3)
        if p > 0:
            for dx, s_ in ((-80, 34), (0, 40), (80, 34)): person2(L, 480 + dx, y + 125 - int((1 - p) * 30), s_, fade(DG, PAPER, p))
        cv2.line(L, (620, y + 70), (850, y + 70), GREYL, 8, AA); cv2.line(L, (620, y + 112), (790, y + 112), GREYL, 8, AA)
    def icon2(L, y):
        p = pop(tt - 0.1, 0.3)
        if p > 0: ibook(L, 400, y + 92, int(110 * (0.6 + 0.4 * p)), int(90 * (0.6 + 0.4 * p)), MINT)
        p2 = pop(t2 - 0.1, 0.3)
        if p2 > 0:
            for r, c in ((60, WHITE), (42, MINT), (24, WHITE), (10, REDL if False else GOLDD)):
                cv2.circle(L, (560, y + 92), int(r * (0.6 + 0.4 * p2)), c, -1, AA); cv2.circle(L, (560, y + 92), int(r * (0.6 + 0.4 * p2)), INK, 3, AA)
        cv2.line(L, (660, y + 70), (880, y + 70), GREYL, 8, AA); cv2.line(L, (660, y + 112), (820, y + 112), GREYL, 8, AA)
    h1 = pop(tp, 0.3); h2 = pop(td, 0.3)
    checkrow(L, 500 + oy, h1, (TA - t1 - 0.25) / 0.45, icon1)
    checkrow(L, 760 + oy, h2, (TA - t2 - 0.15) / 0.45, icon2)
    return L
def s9(L):
    lab_("3 und 4", DG, pop(0.0, 0.4))
    tl = T(9, "Lösungen"); tso = T(9, "sofort")
    pm = pop(0.0, 0.5); oy = int((1 - pm) * 220)
    lx = -int(ease((TA - 2.3) / 0.6) * 640)
    rrect(L, 40 + lx, 400 + oy, 520 + lx, 1020 + oy, 30, fill=(214, 240, 236), line=DG, th=7)
    rrect(L, 560, 400 + oy, 1040, 1020 + oy, 30, fill=(255, 246, 214), line=GOLDD, th=7)
    heft(L, 330 + lx, 720 + oy, 250, 330, -3, WHITE, nl=5)
    key(L, 145 + lx, 640 + oy, -40, 150)
    cx, cy = 800, 730 + oy
    spin = (TA * 600) if TA < tso else 0
    clock(L, cx, cy, 160, -90 + spin, -90 + spin / 12, INK, 10)
    bolt(L, 965, 625 + oy, 62, GOLD)
    for (bx, t0) in ((470 + lx, tl), (990, tso)):
        p = ease((TA - t0 - 0.05) / 0.4)
        cv2.circle(L, (bx, 470 + oy), 52, WHITE, -1, AA); cv2.circle(L, (bx, 470 + oy), 52, MINT if p > 0 else GREY, 7, AA)
        if p > 0: check(L, bx, 470 + oy, 64, MINT, 13, min(p, 1))
    return L
PATH_S9 = [(1.4, 1.0, 540, 675), (2.5, 1.55, 760, 700), (4.2, 1.6, 770, 710), (6.0, 1.5, 770, 720)]

def waage(L, cx, cy, tilt, col, itemL, itemR):
    cv2.line(L, (cx, cy), (cx, cy + 470), col, 14, AA)
    cv2.ellipse(L, (cx, cy + 480), (150, 28), 0, 0, 360, col, -1, AA)
    a = math.radians(tilt); dx, dy = 340 * math.cos(a), 340 * math.sin(a)
    l, r = (int(cx - dx), int(cy - dy)), (int(cx + dx), int(cy + dy))
    cv2.line(L, l, r, col, 14, AA)
    for (x, y), it in ((l, itemL), (r, itemR)):
        pyy = y + 230
        cv2.line(L, (x, y), (x - 100, pyy - 10), col, 5, AA); cv2.line(L, (x, y), (x + 100, pyy - 10), col, 5, AA)
        cv2.ellipse(L, (x, pyy - 10), (120, 34), 0, 0, 180, col, -1, AA)
        if it: it(L, x, pyy - 22)
    cv2.circle(L, (cx, cy), 24, GOLD, -1, AA); cv2.circle(L, (cx, cy), 24, col, 5, AA)
def s10(L):
    bg = DG
    lab_("Und bei dir?", WHITE, 1.0, 262, 120)
    tb = T(10, "Buch"); ta_ = T(10, "alles")
    tilt = 0.0
    if TA > tb: tilt += 10 * ease((TA - tb) / 0.5)
    if TA > ta_ - 0.2: tilt -= 22 * ease((TA - ta_ + 0.2) / 0.6)
    tilt += 2.5 * math.sin(TA * 3.2) * ease((TA - 0.3) / 0.5) + (1.8 * math.sin(TA * 3.2) if TA <= 0.3 else 0)
    pl = pop(T(10, "Unterricht,") - 0.4, 0.4); pr = pop(tb - 0.1, 0.35)
    def itL(L, x, y):
        if ta_ - 0.2 > TA and False: return
        p = pop(ta_ - 0.3, 0.35)
        if p > 0: rsheet(L, x, y - 85 - int((1 - p) * 120), 130, 160, 0, PAPER, INK, True, (150, 175, 168))
    def itR(L, x, y):
        if pr > 0: ibook(L, x, y - 50 - int((1 - pr) * 120), 150, 100, MINT)
    waage(L, 540, 660, tilt, WHITE, itL, itR)
    for k, (qx, qy, qs) in enumerate(((540, 470, 170), (270, 520, 100), (810, 520, 100))):
        p = 1.0 if k == 0 else pop(0.3 + 0.2 * k, 0.4)
        if p > 0: TXT.append((qx, qy + int(10 * math.sin(TA * 3 + k)), "?", HEAD(int(qs * (0.6 + 0.4 * p))), fade(GOLD, bg, p), "mm"))
    return L
SCENES = {1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10}
PATH = {3: PATH_S3, 6: PATH_S6, 9: PATH_S9}

STILL_PTS = {1: [-0.4, 0.6, 2.0, 3.2], 2: [0.5, 2.5, 3.6, 4.4, 5.0], 3: [0.8, 2.2, 4.0, 5.6, 6.8], 4: [0.6, 2.0, 3.0, 4.4, 6.0],
 5: [0.6, 2.2, 3.4, 4.6, 5.8], 6: [0.8, 3.2, 5.0, 5.8, 7.4], 7: [0.6, 3.0, 4.6, 5.4, 6.3], 8: [0.8, 2.6, 3.8, 5.0, 6.2], 9: [0.8, 1.9, 3.0, 4.4, 5.6], 10: [-0.4, 1.2, 2.2, 3.6, 4.5]}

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

CH = {}
def chrome_for(i):
    # Rahmen (Kicker, Seitenzahl, Logo, Handle) als eigene Ebene: wird beim Zoom ausgeblendet, damit keine Randfragmente entstehen
    if i in CH: return CH[i]
    full = load(f"chrome/c_{i}.png"); bg = DG if i in dark else WHITE
    reg = np.zeros(full.shape[:2], bool); reg[:130] = True; reg[H - 215:, :400] = True; reg[H - 110:, W - 400:] = True
    diff = np.abs(full.astype(int) - np.array(bg)[None, None, :]).max(axis=2) > 6
    CH[i] = (full, reg & diff); return CH[i]
def zfade(i, ta):
    if i not in PATH: return 1.0
    return min(max(1 - (cam(i, ta)[0] - 1.0) / 0.08, 0), 1)
def frame(i, ta):
    global TA
    TA = ta; TXT.clear(); LAB.clear()
    bg = DG if i in dark else WHITE
    L = np.empty((H, W, 3), np.uint8); L[:] = bg
    L = SCENES[i](L)
    L = text(L, TXT) if TXT else L
    L = zoom(L, i, ta)
    g = zfade(i, ta)
    full, m = chrome_for(i)
    if g > 0.01:
        a = (m * g)[..., None]; L = (L * (1 - a) + full * a).astype(np.uint8)
    if LAB:
        items = []
        for (s, col, p, y, size) in LAB:
            if p * g > 0.01: items.append((540, y, s, HEAD(size), fade(col, bg, min(p, 1) * g), "mm"))
        if items: L = text(L, items)
    sc = SH / H; tw = int(W * sc)
    small = cv2.resize(L, (tw, SH), interpolation=cv2.INTER_AREA)
    canvas = np.empty((1920, 1080, 3), np.uint8); canvas[:] = bg
    x = (1080 - tw) // 2; canvas[SLIDE_Y:SLIDE_Y + SH, x:x + tw] = small
    return caption(canvas, i, ta)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        os.makedirs("stills", exist_ok=True)
        pts = eval(sys.argv[2]) if len(sys.argv) > 2 else STILL_PTS
        for i, tl in pts.items():
            for t in tl: cv2.imwrite(f"stills/s{i}_{t}.png", cv2.cvtColor(frame(i, t), cv2.COLOR_RGB2BGR))
    else:
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS),
            "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "stumm.mp4"], stdin=subprocess.PIPE)
        for i in range(1, NS + 1):
            for f in range(int(FPS * DUR[i - 1])):
                proc.stdin.write(frame(i, (f / FPS - A0) * K).tobytes())
        proc.stdin.close(); proc.wait(); print("fertig", sum(DUR))
