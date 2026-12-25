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
# ================= Selbstkontrolle und KI: Szenen =================
def T(i, w):
    for x in WORDS[i]:
        if x[0].lower().startswith(w.lower()): return x[1]
    raise KeyError((i, w))
def I(*a): return tuple(int(round(v)) for v in a)
def pl(t0, d=0.5):
    u = (TA - t0) / d
    return math.sin(math.pi * u) if 0 < u < 1 else 0.0
CHALK = (236, 241, 237); GREENL = (214, 240, 236); GOLDD2 = (196, 140, 30)
def glow(L, cx, cy, r, col, a):
    if a <= 0.01: return
    o = L.copy(); cv2.circle(o, I(cx, cy), int(r), col, -1, AA); cv2.addWeighted(o, a, L, 1 - a, 0, L)
def dashed_circle(L, cx, cy, r, col, th=5, n=20, rot=0.0):
    for k in range(n):
        a0 = rot + k * 360 / n
        cv2.ellipse(L, I(cx, cy), I(r, r), 0, a0, a0 + 360 / n * 0.55, col, th, AA)
def spark4(L, cx, cy, r, col, rot=0.0):
    pts = []
    for k in range(8):
        a = math.radians(rot + k * 45); rr = r if k % 2 == 0 else r * 0.27
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    cv2.fillPoly(L, [np.array(pts, np.int32)], col, AA)
def smiley(L, cx, cy, r, mood=1):
    cv2.circle(L, I(cx, cy), r, GOLD, -1, AA); cv2.circle(L, I(cx, cy), r, GOLDD2, max(r // 12, 3), AA)
    dk = (90, 55, 20)
    for sg in (-1, 1): cv2.circle(L, I(cx + sg * r * 0.36, cy - r * 0.15), max(int(r * 0.1), 3), dk, -1, AA)
    if mood > 0: cv2.ellipse(L, I(cx, cy + r * 0.05), I(r * 0.5, r * 0.42), 0, 20, 160, dk, max(r // 10, 3), AA)
    else:
        cv2.ellipse(L, I(cx, cy + r * 0.62), I(r * 0.4, r * 0.28), 0, 200, 340, dk, max(r // 10, 3), AA)
        for sg in (-1, 1): cv2.line(L, I(cx + sg * r * 0.55, cy - r * 0.32), I(cx + sg * r * 0.2, cy - r * 0.5), dk, max(r // 12, 3), AA)
        cv2.ellipse(L, I(cx + r * 0.52, cy + r * 0.12), I(r * 0.08, r * 0.14), 0, 0, 360, (140, 195, 235), -1, AA)
def bulb(L, cx, cy, r):
    cv2.circle(L, I(cx, cy), r, GOLD, -1, AA); cv2.circle(L, I(cx, cy), r, GOLDD2, 5, AA)
    rrect(L, cx - r // 2, cy + int(r * 0.85), cx + r // 2, cy + int(r * 1.5), 6, fill=GREY, line=INK, th=4)
    for a in (-60, -30, 0, 30, 60):
        x = math.radians(a - 90); cv2.line(L, I(cx + (r + 14) * math.cos(x), cy + (r + 14) * math.sin(x)), I(cx + (r + 40) * math.cos(x), cy + (r + 40) * math.sin(x)), GOLDD2, 6, AA)
def label(txt, col, bg, p=1.0, y=1055, size=76):
    if p > 0: TXT.append((540, y, txt, HEAD(size), fade(col, bg, min(p, 1)), "mm"))
def check_tip(cx, cy, s, p):
    pts = [(cx - 0.5 * s, cy), (cx - 0.15 * s, cy + 0.4 * s), (cx + 0.55 * s, cy - 0.45 * s)]
    ln = [math.dist(pts[0], pts[1]), math.dist(pts[1], pts[2])]; d = sum(ln) * min(max(p, 0), 1)
    if d <= ln[0]: f = d / ln[0]; return (pts[0][0] + (pts[1][0] - pts[0][0]) * f, pts[0][1] + (pts[1][1] - pts[0][1]) * f)
    f = (d - ln[0]) / ln[1]; return (pts[1][0] + (pts[2][0] - pts[1][0]) * f, pts[1][1] + (pts[2][1] - pts[1][1]) * f)
def gcheck(L, cx, cy, s, p):  # goldener Haken mit dunklem Rand
    if p <= 0: return
    check(L, cx, cy, s, GOLDD2, 22, p); check(L, cx, cy, s, GOLD, 14, p)

# ---------- Folie 1 (dunkel): Uhr, Zeit, zwei Symbole ----------
def s1(L):
    bg = DG; cx, cy, r = 540, 520, 250
    tz = T(1, "Zeit"); tL = T(1, "Selbstkontrolle"); tR = T(1, "KI"); t2 = T(1, "zwei")
    k = math.floor(TA * 2); f = TA * 2 - k
    sec = -90 + 12 * (k + ease(f / 0.3))
    jump = ease((TA - tz) / 0.2)
    mn = -90 + 120 + 55 * jump + TA * 1.2
    hr = -60 + TA * 0.1 + 6 * jump
    pb = (TA - tz) / 0.7
    if 0 < pb < 1:
        cv2.circle(L, I(cx, cy), int(r + 24 + 110 * ease(pb)), fade(GOLD, bg, 1 - pb), 10, AA)
        for a in (-40, 40, 140, 220): cv2.line(L, I(cx + (r + 50) * math.cos(math.radians(a - 90)), cy + (r + 50) * math.sin(math.radians(a - 90))), I(cx + (r + 50 + 45 * (1 - pb)) * math.cos(math.radians(a - 90)), cy + (r + 50 + 45 * (1 - pb)) * math.sin(math.radians(a - 90))), GOLD, 8, AA)
    cv2.circle(L, I(cx, cy), r, (30, 94, 77), -1, AA)
    cv2.circle(L, I(cx, cy), r, GOLD, 22, AA)
    cv2.circle(L, I(cx, cy), r - 20, GOLDD2, 4, AA)
    for q in range(12):
        a = math.radians(q * 30); w = 12 if q % 3 == 0 else 7
        cv2.line(L, I(cx + (r - 58) * math.cos(a), cy + (r - 58) * math.sin(a)), I(cx + (r - 34) * math.cos(a), cy + (r - 34) * math.sin(a)), GOLD, w, AA)
    for ang, ln, t, col in [(hr, r * 0.5, 20, GOLD), (mn, r * 0.76, 14, GOLD), (sec, r * 0.84, 6, (150, 225, 215))]:
        a = math.radians(ang); cv2.line(L, I(cx - 0.12 * ln * math.cos(a), cy - 0.12 * ln * math.sin(a)), I(cx + ln * math.cos(a), cy + ln * math.sin(a)), col, t, AA)
    cv2.circle(L, I(cx, cy), 16, GOLD, -1, AA)
    for (x, t0, kind) in [(210, t2, "L"), (870, t2 + 0.25, "R")]:
        y = 905; p = pop(t0, 0.35)
        if p > 0 and TA < (tL if kind == 'L' else tR) - 0.1: dashed_circle(L, x, y, 104, fade(WHITE, bg, 0.5 * p), 5, 20, TA * 20)
    pL = pop(tL - 0.1, 0.35)
    if pL > 0:
        rr = int(100 * (0.75 + 0.25 * pL)); cv2.circle(L, (210, 905), rr, (30, 94, 77), -1, AA); cv2.circle(L, (210, 905), rr, MINT, 9, AA)
        person(L, 210, 905 + int(0.4 * 62 * pL) , int(62 * pL), MINT)
        pc = pop(tL + 0.35, 0.3)
        if pc > 0:
            bx, by = 280, 835; cv2.circle(L, (bx, by), int(40 * pc), MINT, -1, AA); cv2.circle(L, (bx, by), int(40 * pc), WHITE, 4, AA)
            check(L, bx, by, 34 * pc, WHITE, 8, min(1.0, pc))
    pR = pop(tR - 0.1, 0.35)
    if pR > 0:
        rr = int(100 * (0.75 + 0.25 * pR)); cv2.circle(L, (870, 905), rr, (30, 94, 77), -1, AA); cv2.circle(L, (870, 905), rr, GOLD, 9, AA)
        spark4(L, 870, 905, 66 * pR, GOLD, TA * 25)
        spark4(L, 925, 850, 24 * pR, WHITE, 0); spark4(L, 820, 960, 18 * pR, GOLD, 0)
    label("ZEIT", WHITE, bg, 1.0, 1060, 84)
    return L

# ---------- Folie 2: Schueler am Pult, Loesungsblatt, Haken ----------
def s2(L):
    tS = T(2, "Schüler"); tH = T(2, "Arbeitsblättern"); tL = T(2, "Lösungen"); tK = T(2, "kontrollieren")
    pp = pop(tS - 0.2, 0.4)
    person(L, 230, 800, int(175 * (0.7 + 0.3 * pp)), fade(MINT, WHITE, max(pp, 0.001)))
    rrect(L, 60, 830, 1020, 895, 18, fill=DG)
    for x in (130, 890): cv2.rectangle(L, (x, 895), (x + 46, 1000), DG, -1, AA)
    ph = pop(tH - 0.1, 0.4)
    if ph > 0: heft(L, 590, 730, 330, 240, -2, PAPER, nl=4)
    ps = pop(tL - 0.2, 0.5)
    if ps > 0:
        x = int(lerp(1120, 790, ps)); rrect(L, x, 590, x + 190, 830, 14, fill=GREENL, line=MINT, th=5)
        for q in range(3): cv2.line(L, (x + 24, 640 + q * 32), (x + 166 - (q % 2) * 40, 640 + q * 32), MINT, 6, AA)
        gcheck(L, x + 95, 760, 80, (TA - tL - 0.2) / 0.4)
    pc = (TA - tK) / 0.7
    cx0, cy0, sz = 610, 765, 90
    if pc > 0: check(L, cx0, cy0, sz, MINT, 16, min(pc, 1))
    rest = (405, 815)
    if pc <= 0: tip = rest
    else:
        mv = ease((TA - tK + 0.1) / 0.3)
        tp = check_tip(cx0, cy0, sz, pc); tip = (lerp(rest[0], tp[0], mv), lerp(rest[1], tp[1], mv))
    if pp > 0.3:
        pen_end = (tip[0] + 100, tip[1] - 60)
        cv2.line(L, I(*tip), I(*pen_end), (30, 140, 90), 16, AA); cv2.line(L, I(*tip), I(tip[0] + 14, tip[1] - 8), DG, 16, AA)
    label("SELBST", DG, WHITE, 1.0, 1060, 76)
    return L

# ---------- Folie 3: Buchstapel mit aufgeschlagenem Buch ----------
def s3(L):
    tL = T(3, "nur"); tBu = T(3, "Buch")
    for k, (y0, y1, x0, x1, col) in enumerate([(900, 1000, 130, 950, DG), (800, 900, 175, 905, MINT), (710, 800, 150, 930, (30, 120, 106))]):
        p = pop(0.05 + 0.18 * k, 0.35)
        if p <= 0: continue
        oy = int((1 - p) * -380)
        rrect(L, x0, y0 + oy, x1, y1 + oy, 14, fill=col, line=INK, th=5)
        for q in (40, 62): cv2.line(L, (x0 + q, y0 + oy + 8), (x0 + q, y1 + oy - 8), GOLD if q == 40 else WHITE, 6, AA)
        cv2.line(L, (x1 - 60, y0 + oy + 22), (x1 - 60, y1 + oy - 22), (235, 240, 236), 5, AA)
    lift = ease((TA - tBu) / 0.35); dy = -int(120 * lift) + (int(8 * math.sin((TA - tBu) * 6)) if TA > tBu else 0)
    po = pop(0.5, 0.4)
    if po > 0:
        dy += int((1 - po) * -300)
        cover = [(125, 380), (540, 412), (955, 380), (955, 705), (540, 740), (125, 705)]
        cv2.fillPoly(L, [np.array([(x, y + dy) for x, y in cover], np.int32)], DG, AA)
        lp = [(150, 400), (534, 430), (534, 712), (150, 678)]; rp = [(546, 430), (930, 400), (930, 678), (546, 712)]
        for P in (lp, rp):
            A = np.array([(x, y + dy) for x, y in P], np.int32); cv2.fillPoly(L, [A], PAPER, AA); cv2.polylines(L, [A], True, INK, 4, AA)
        for q in range(6):
            for (xa, xb, topf) in [(180, 505, lambda x: 400 + (x - 150) * 30 / 384), (580, 900, lambda x: 430 - (x - 546) * 30 / 384)]:
                yy = 60 + q * 42
                cv2.line(L, I(xa, topf(xa) + yy + dy), I(xb - (q % 2) * 60, topf(xb - (q % 2) * 60) + yy + dy), GREYL, 7, AA)
        # Seitenzahl-Symbol
        cv2.circle(L, (880, 625 + dy), 36, GOLD, -1, AA); cv2.circle(L, (880, 625 + dy), 36, GOLDD2, 4, AA)
        TXT.append((880, 626 + dy, "47", BODY(34, "Bold"), INK, "mm"))
        # Loesungs-Streifen klappt auf
        pstr = ease((TA - tL) / 0.5)
        if pstr > 0:
            b = lambda x: 678 + (x - 546) * 34 / 384 * (-1) + 34 * (546 - 546) / 384
            yb = lambda x: 712 - (x - 546) * 34 / 384
            h = 140 * pstr
            Q = np.array([(600, yb(600) + dy), (880, yb(880) + dy), (880, yb(880) + h + dy), (600, yb(600) + h + dy)], np.int32)
            cv2.fillPoly(L, [Q], GREENL, AA); cv2.polylines(L, [Q], True, MINT, 5, AA)
            if h > 60:
                for q in range(2): cv2.line(L, I(630, yb(630) + 36 + q * 30 + dy), I(840 - q * 60, yb(840) + 36 + q * 30 + dy), MINT, 6, AA)
            gcheck(L, 740, yb(740) + 98 + dy, 60, (TA - tL - 0.35) / 0.35)
    label("BUCH", DG, WHITE, 1.0, 1062, 76)
    return L

# ---------- Folie 4: Tafel, Ablauf aus drei Piktogrammen ----------
def picto(L, k, cx, cy, col, op=0.0):
    if k == 0:
        cv2.rectangle(L, I(cx - 45, cy - 30), I(cx + 45, cy + 55), col, 6, AA)
        if op > 0.5: check(L, cx, cy + 14, 44, col, 8, min(1, (op - 0.5) * 2))
        hf = 85 * math.cos(op * math.pi)
        if hf > 0:
            rrect(L, cx - 45, cy - 30, cx + 45, cy - 30 + hf, 4, fill=(24, 82, 66), line=col, th=6)
            for q in range(2):
                if hf > 40: cv2.line(L, I(cx - 25, cy - 8 + q * 28), I(cx + 25, cy - 8 + q * 28), col, 5, AA)
        else:
            w = 45 - 8 * (1 + hf / 85) * -1 if False else 45 - 10 * (-hf / 85)
            rrect(L, cx - w, cy - 30 + hf, cx + w, cy - 30, 4, fill=(24, 82, 66), line=col, th=6)
    elif k == 1:
        rrect(L, cx - 48, cy - 62, cx + 48, cy + 62, 8, fill=None, line=col, th=6)
        for q in range(3): cv2.line(L, I(cx - 28, cy - 30 + q * 30), I(cx + 28 - (q % 2) * 12, cy - 30 + q * 30), col, 5, AA)
        cv2.ellipse(L, I(cx, cy), I(40, 16), 0, 0, 360, col, 6, AA)
        cv2.line(L, I(cx + 50, cy + 70), I(cx + 78, cy + 20), col, 9, AA)
    else:
        cv2.rectangle(L, I(cx - 62, cy + 10), I(cx + 62, cy + 62), col, 6, AA); cv2.line(L, I(cx - 70, cy + 10), I(cx + 70, cy + 10), col, 6, AA)
        rrect(L, cx - 32, cy - 56, cx + 32, cy + 6, 6, fill=None, line=col, th=5)
        cv2.line(L, I(cx, cy - 78), I(cx, cy - 66), col, 6, AA)
        arrow(L, (cx + 82, cy - 70), (cx + 82, cy - 14), col, 7, 20)
def s4(L):
    tg = T(4, "geübt"); tR = T(4, "Ritual"); tLo = T(4, "Lösungen"); tU = T(4, "Umgang")
    rrect(L, 70, 290, 1010, 960, 26, fill=(150, 110, 72), line=INK, th=5)
    rrect(L, 98, 318, 982, 932, 12, fill=(24, 82, 66), line=None)
    rrect(L, 110, 950, 970, 978, 8, fill=(150, 110, 72), line=INK, th=4)
    cv2.line(L, (800, 962), (850, 962), WHITE, 12, AA); cv2.rectangle(L, (590, 954), (690, 972), GREYL, -1, AA)
    xs = [270, 540, 810]; cy = 625
    for k, x in enumerate(xs):
        pp = pop(tU + 0.28 * k, 0.4)
        lit = ease((TA - (tg + 0.28 * k)) / 0.2)
        col = fade(GOLD, CHALK, lit)
        if pp <= 0.02: dashed_circle(L, x, cy, 100, (120, 160, 150), 5, 20, 0); continue
        cv2.circle(L, (x, cy), 100, col, 7, AA)
        picto(L, k, x, cy, col, ease((TA - tLo) / 0.5) if k == 0 else 0.0)
        if lit > 0: glow(L, x, cy, 100, GOLD, 0.18 * lit)
    for k in range(2):
        pa = pop(tU + 0.28 * k + 0.2, 0.3)
        if pa > 0: arrow(L, (xs[k] + 118, cy), (xs[k + 1] - 118, cy), fade(CHALK, (24, 82, 66), pa), 7, 22)
    pr = min(max((TA - tR) / 0.7, 0), 1)
    if pr > 0:
        P = rpts(125, 475, 955, 775, 120, 14); n = int(len(P) * pr)
        if n > 1: cv2.polylines(L, [P[:n]], False, (120, 225, 215), 9, AA)
    label("RITUAL", DG, WHITE, 1.0, 1062, 76)
    return L

# ---------- Folie 5: Klassenraum von oben ----------
def s5(L):
    tN = T(5, "nicht"); tJ = T(5, "jeder")
    rrect(L, 100, 220, 980, 800, 20, fill=(240, 245, 243), line=INK, th=6)
    cv2.rectangle(L, (330, 236), (750, 252), INK, -1, AA)
    cols, rows = 5, 4
    dark_ids = {(0, 1): 0.0, (2, 2): 0.18, (1, 3): 0.36, (4, 0): 0.54, (0, 3): 0.72}
    group = {(3, 2), (4, 2), (3, 3), (4, 3)}
    for r_ in range(rows):
        for c in range(cols):
            x = 200 + c * 170; y = 360 + r_ * 110
            p = pop(0.05 + 0.03 * (c + r_ * cols), 0.3)
            if p <= 0: continue
            col = MINT
            if (c, r_) in dark_ids: col = fade(INK, MINT, ease((TA - tN - dark_ids[(c, r_)]) / 0.2))
            jx = jy = 0
            if (c, r_) in group and TA > tN:
                a = min((TA - tN) / 0.2, 1); jx = int(a * 9 * math.sin(TA * 31 + c * 2)); jy = int(a * 7 * math.cos(TA * 27 + r_))
            cv2.circle(L, (x + jx, y + jy), int(32 * p), col, -1, AA)
    if TA > tN:
        a = min((TA - tN) / 0.2, 1)
        for zy in (525, 635, 745):
            ph = int(TA * 7)
            pts = [(690 + j * 30, zy + (16 if (j + ph) % 2 else -16) * a) for j in range(8)]
            cv2.polylines(L, [np.array([I(*p_) for p_ in pts], np.int32)], False, GOLDD2, 6, AA)
    # Lehrerpult
    rrect(L, 430, 262, 650, 300, 8, fill=DG)
    ps = pop(tJ, 0.35)
    if ps > 0: smiley(L, 540, 902, int(82 * ps), -1)
    label("NICHT ÜBERALL", DG, WHITE, 1.0, 1062, 64)
    return L

# ---------- Folie 6: Studie mit Balkendiagramm ----------
def s6(L):
    tHw = T(6, "Hinweise"); tD = T(6, "Durchschnitt"); tV = T(6, "verbessern")
    pb = pop(0.05, 0.4); oy = int((1 - pb) * 60)
    cover = np.array([(80, 220 + oy), (990, 220 + oy), (990, 940 + oy), (80, 940 + oy)], np.int32)
    cv2.fillPoly(L, [cover], DG, AA)
    rrect(L, 98, 236 + oy, 536, 924 + oy, 10, fill=PAPER, line=None); rrect(L, 544, 236 + oy, 982, 924 + oy, 10, fill=PAPER, line=None)
    if pb < 0.95: return label("HINWEISE", DG, WHITE, pb, 1060, 76) or L
    for q in range(2): cv2.line(L, (140, 285 + q * 30), (500 - q * 70, 285 + q * 30), GREYL, 8, AA)
    for q in range(2): cv2.line(L, (590, 285 + q * 30), (940 - q * 80, 285 + q * 30), GREYL, 8, AA)
    base = 860
    cv2.line(L, (180, 400), (180, base), INK, 7, AA); cv2.line(L, (180, base), (920, base), INK, 7, AA)
    pg = ease((TA - tV) / 0.7)
    hL = 220; hR = 220 + 190 * pg
    pbars = pop(0.5, 0.4)
    rrect(L, 320, base - int(hL * pbars), 460, base, 6, fill=MINT)
    rrect(L, 640, base - int(hR * pbars), 780, base, 6, fill=MINT)
    pq = pop(tHw, 0.3) * (1 - pop(tHw + 1.1, 0.3))
    if pq > 0.02: TXT.append((710, 560 + int(10 * math.sin(TA * 4)), "?", HEAD(max(int(130 * pq), 8)), GOLD, "mm"))
    pm = min(max((TA - tD + 0.1) / 0.6, 0), 1)
    my = base - 220
    if pm > 0:
        x = 150
        while x < 950 * pm + 150 * (1 - pm) and x < 940:
            cv2.line(L, (x, my), (min(x + 26, int(150 + 800 * pm)), my), GOLDD2, 7, AA); x += 44
    if pg > 0:
        arrow(L, (850, base - 40), (850, base - 40 - 150 * pg), GOLD, 14, 40)
    label("HINWEISE", DG, WHITE, 1.0, 1060, 76)
    return L

# ---------- Folie 7: Rechner, Chat, Grundgeruest-Raster ----------
def s7(L):
    tK = T(7, "KI"); tG = T(7, "Grundgerüst"); tA = T(7, "abgeben"); tE = T(7, "erstellt"); tM = T(7, "gutes")
    # Blatt zuerst (kommt hinter dem Rechner hervor)
    pb = ease((TA - tE) / 0.7)
    if pb > 0:
        y = int(lerp(560, 705, pb))
        rrect(L, 425, y, 655, y + 290, 14, fill=PAPER, line=INK, th=5)
        for q in range(2): cv2.line(L, (455, y + 38 + q * 30), (625 - q * 50, y + 38 + q * 30), MINT, 8, AA)
        for q in range(3): cv2.line(L, (455, y + 215 + q * 26), (625 - (q % 2) * 40, y + 215 + q * 26), GREYL, 6, AA)
        ps = pop(tM - 0.05, 0.4)
        if ps > 0:
            spark4(L, 540, y + 140, 20 * ps, GOLD, 0)
            star(L, 540, y + 138, int(70 * ps), GOLD); cv2.polylines(L, [np.array([(540 + (70 * ps if k % 2 == 0 else 70 * ps * .45) * math.cos(-math.pi / 2 + k * math.pi / 5), y + 138 + (70 * ps if k % 2 == 0 else 70 * ps * .45) * math.sin(-math.pi / 2 + k * math.pi / 5)) for k in range(10)], np.int32).reshape(-1, 1, 2)], True, GOLDD2, 5, AA)
    # Rechner
    rrect(L, 450, 250, 1010, 640, 26, fill=DG, line=INK, th=5)
    rrect(L, 472, 272, 988, 618, 10, fill=WHITE)
    rrect(L, 410, 640, 1050, 678, 14, fill=DG, line=INK, th=5)
    cv2.rectangle(L, (472, 272), (988, 306), GREENL, -1)
    for q, c in enumerate([MINT, GOLD, GREY]): cv2.circle(L, (496 + q * 26, 289), 8, c, -1, AA)
    pk = pop(tK, 0.4)
    if pk > 0: spark4(L, 940, 289, 18 * pk, GOLDD2, TA * 20)
    tl_ = T(7, "abgeben") + 0.7
    pu = pop(tl_, 0.3)
    if pu > 0:
        rrect(L, 780, 325, 960, 400, 18, fill=GREENL, line=MINT, th=4)
        rrect(L, 800, 340, 840, 385, 4, fill=PAPER, line=INK, th=3)
        for q in range(2): cv2.line(L, (856, 350 + q * 22), (940 - q * 30, 350 + q * 22), MINT, 6, AA)
    pa = pop(tl_ + 0.3, 0.3)
    if pa > 0:
        rrect(L, 495, 430, 760, 520, 18, fill=(236, 238, 237), line=GREY, th=4)
        for q in range(2): cv2.line(L, (520, 458 + q * 28), (730 - q * 70, 458 + q * 28), GREY, 7, AA)
    for q in range(3):
        a = 0.3 + 0.7 * (math.sin(TA * 7 - q * 1.0) * 0.5 + 0.5)
        if tK + 0.3 < TA < tl_ + 0.3 or TA > tE: cv2.circle(L, (520 + q * 34, 575), 9, fade(MINT, WHITE, a), -1, AA)
    # Raster
    pr = pop(T(7, "Mit") - 0.1, 0.4)
    if pr > 0:
        oy = int((1 - pr) * 50)
        rrect(L, 60, 280 + oy, 400, 640 + oy, 20, fill=WHITE, line=DG, th=6)
        rrect(L, 60, 280 + oy, 400, 335 + oy, 20, fill=DG)
        cv2.rectangle(L, (60, 315 + oy), (400, 335 + oy), DG, -1)
        for q in range(3): cv2.line(L, (95 + q * 30, 308 + oy), (115 + q * 30, 308 + oy), WHITE, 6, AA)
        fl = [(88, 362), (232, 362), (88, 492), (232, 492)]
        for q, (fx, fy) in enumerate(fl):
            f_ = ease((TA - (tG + 0.18 * q)) / 0.25)
            col = fade(MINT, WHITE, f_)
            rrect(L, fx, fy + oy, fx + 130, fy + 115 + oy, 12, fill=col if f_ > 0 else None, line=MINT if f_ > 0 else GREY, th=5)
            if f_ > 0.3: cv2.line(L, (fx + 22, fy + 40 + oy), (fx + 108, fy + 40 + oy), WHITE, 7, AA); cv2.line(L, (fx + 22, fy + 70 + oy), (fx + 80, fy + 70 + oy), WHITE, 7, AA)
    # Zettel fliegt
    u = (TA - tA) / 0.8
    if 0 < u < 1:
        e = ease(u); x, y = bez((230, 470), (520, 200), (800, 360), e)
        sc = 1 - 0.45 * e
        w, h = int(86 * sc), int(104 * sc)
        rrect(L, int(x - w / 2), int(y - h / 2), int(x + w / 2), int(y + h / 2), 6, fill=PAPER, line=INK, th=4)
        for q in range(3): cv2.line(L, (int(x - w / 2 + 12), int(y - h / 2 + 22 + q * 22 * sc)), (int(x + w / 2 - 12), int(y - h / 2 + 22 + q * 22 * sc)), MINT, 5, AA)
    label("GRUNDGERÜST", DG, WHITE, 1.0, 1062, 64)
    return L

# ---------- Folie 8: Lehrkraft mit Lupe ueber Blatt ----------
def s8(L):
    tV = T(8, "viel"); tF = T(8, "Fachwissen"); tE = T(8, "Ende"); tN = T(8, "noch"); tD = T(8, "drüber")
    pt = pop(0.0, 0.4)
    person(L, 880, 800, int(125 * (0.7 + 0.3 * pt)), fade(DG, WHITE, max(pt, 0.001)))
    pb = pop(tF, 0.4)
    if pb > 0: bulb(L, 880, 480 - int((1 - pb) * -30), int(40 * pb))
    # Stapel links
    ncur = 2 + int(max(0, min((TA - tV) / 0.11, 8)))
    for k in range(ncur):
        p = pop(0.0 if k < 2 else tV + 0.11 * (k - 2), 0.2)
        out = 0.0
        if TA > tE:
            idx_from_top = ncur - 1 - k
            if k >= 2: out = ease((TA - tE - 0.12 * idx_from_top) / 0.35)
        if p <= 0: continue
        x = 60 + (k % 2) * 8 - int(out * 420); y = 900 - k * 20 - int((1 - p) * 60)
        rrect(L, x, y, x + 190, y + 70, 8, fill=PAPER, line=INK, th=4)
        cv2.line(L, (x + 20, y + 30), (x + 150, y + 30), GREYL, 5, AA)
    # Blatt
    sheet(L, 330, 470, 360, 470, 9)
    pm = (TA - tN) / 1.0
    lx = lerp(400, 650, ease((TA - tN) / 0.9)) if TA > tN else 400 + 6 * math.sin(TA * 2)
    ly = 640 + (20 * math.sin(TA * 2.2) if TA <= tN else 0)
    pl_ = pop(0.3, 0.4)
    if pl_ > 0:
        r = int(88 * pl_)
        hx, hy = lx + r * 1.55, ly + r * 1.55
        lens(L, int(lx), int(ly), r)
    if TA > tD + 0.2:
        pc = (TA - tD - 0.2) / 0.5
        check(L, 590, 850, 100, MINT, 18, min(max(pc, 0), 1))
    label("PRÜFEN", DG, WHITE, 1.0, 1060, 76)
    return L

# ---------- Folie 9: Schild mit Vorhaengeschloss, Silhouette dahinter ----------
def shield2(L, cx, cy, s, fillc, line):
    pts = [(cx - 110 * s, cy - 120 * s), (cx, cy - 150 * s), (cx + 110 * s, cy - 120 * s), (cx + 110 * s, cy + 10 * s)]
    for k in range(1, 9): pts.append(bez((cx + 110 * s, cy + 10 * s), (cx + 100 * s, cy + 110 * s), (cx, cy + 150 * s), k / 8))
    for k in range(1, 9): pts.append(bez((cx, cy + 150 * s), (cx - 100 * s, cy + 110 * s), (cx - 110 * s, cy + 10 * s), k / 8))
    P = np.array(pts, np.int32); cv2.fillPoly(L, [P], fillc, AA); cv2.polylines(L, [P], True, line, 9, AA)
def lock2(L, cx, cy, k, col):
    cv2.ellipse(L, I(cx, cy - 8 * k), I(50 * k, 62 * k), 0, 180, 360, INK, int(20 * k), AA)
    cv2.line(L, I(cx - 50 * k, cy - 8 * k), I(cx - 50 * k, cy + 6 * k), INK, int(20 * k), AA); cv2.line(L, I(cx + 50 * k, cy - 8 * k), I(cx + 50 * k, cy + 6 * k), INK, int(20 * k), AA)
    rrect(L, cx - 80 * k, cy - 8 * k, cx + 80 * k, cy + 152 * k, int(20 * k), fill=col, line=INK, th=5)
    cv2.circle(L, I(cx, cy + 56 * k), int(15 * k), WHITE, -1, AA)
    cv2.fillPoly(L, [np.array([I(cx - 8 * k, cy + 62 * k), I(cx + 8 * k, cy + 62 * k), I(cx + 12 * k, cy + 108 * k), I(cx - 12 * k, cy + 108 * k)], np.int32)], WHITE, AA)
def namebadge(L, cx, cy, p=1.0):
    rrect(L, cx - 92, cy - 36, cx + 92, cy + 36, 12, fill=(255, 248, 215), line=GOLDD2, th=5)
    cv2.circle(L, (cx - 52, cy), 18, GREY, -1, AA)
    for q in range(2): cv2.line(L, (cx - 18, cy - 12 + q * 24), (cx + 70 - q * 30, cy - 12 + q * 24), GREY, 7, AA)
def s9(L):
    tN = T(9, "Namen"); tD = T(9, "Schülerdaten"); tK = T(9, "KI-Tools"); tF = T(9, "freigegeben")
    ps = pop(0.0, 0.4)
    person(L, 540, 800, int(260 * (0.85 + 0.15 * ps)), (176, 196, 192))
    shield2(L, 540, 690, 1.3, (230, 245, 242), DG)
    gk = ease((TA - tF) / 0.4)
    lc = fade((40, 175, 150), (120, 132, 129), gk)
    if gk > 0: glow(L, 540, 720, int(150 + 30 * math.sin(TA * 6)), (150, 235, 215), 0.35 * gk)
    lock2(L, 540, 672, 0.9, lc)
    if gk > 0:
        for q in range(8):
            a = q * math.pi / 4 + TA * 0.6
            cv2.line(L, I(540 + 170 * math.cos(a), 720 + 170 * math.sin(a)), I(540 + (170 + 34 * gk) * math.cos(a), 720 + (170 + 34 * gk) * math.sin(a)), GOLD, 7, AA)
    # Namensschild
    u = (TA - tN) / 0.9
    if u <= 0: namebadge(L, 540, 566)
    else:
        rrect(L, 448, 530, 632, 602, 12, fill=None, line=GREY, th=3)
        cv2.line(L, (528, 556), (552, 576), RED, 8, AA); cv2.line(L, (552, 556), (528, 576), RED, 8, AA)
        if u < 1:
            tx, ty = bez((540, 566), (900, 300), (1300, 110), ease(u))
            namebadge(L, int(tx), int(ty))
            cross(L, tx, ty, 62, (TA - tN - 0.15) / 0.3, 12)
    # Datenblatt fliegt links hinaus
    ud = (TA - tD) / 0.8
    if 0 < ud < 1:
        x, y = bez((440, 700), (200, 780), (-230, 880), ease(ud))
        sheet(L, int(x - 70), int(y - 90), 140, 180, 3)
    # KI-Tool Chatfenster
    pk = pop(tK, 0.4)
    if pk > 0:
        bubble(L, 120, 250, 390, 380, 300, (222, 242, 238), DG)
        TXT.append((255, 315, "KI", HEAD(max(int(64 * pk), 8)), MINT, "mm"))
    label("KEINE NAMEN", DG, WHITE, 1.0, 1062, 70)
    return L

# ---------- Folie 10 (dunkel): Gabel, zwei Wege ----------
def s10(L):
    bg = DG
    tLo = T(10, "Lösungen"); tK = T(10, "KI"); tQ = T(10, "Material")
    pL = pl(tLo - 0.05, 0.7); pR = pl(tK - 0.05, 0.7)
    sp = pop(0.0, 0.4)
    # Weg
    colL = fade(MINT, (70, 120, 108), min(1, 0.4 + pL)); colR = fade(GOLD, (70, 120, 108), min(1, 0.4 + pR))
    base = (70, 120, 108)
    cv2.line(L, (540, 880), (540, 700), base, 34, AA)
    cv2.line(L, (540, 700), (270, 560), colL, 34, AA); cv2.line(L, (540, 700), (810, 560), colR, 34, AA)
    cv2.circle(L, (540, 700), 17, base, -1, AA)
    for k in range(5):
        cv2.line(L, I(540, 870 - k * 40), I(540, 855 - k * 40), WHITE, 5, AA)
    person(L, 540, 925, int(68 * (0.7 + 0.3 * sp)), WHITE)
    # Ziele
    sc = 1 + 0.22 * pL
    cv2.circle(L, (250, 470), int(112 * sc), (30, 94, 77), -1, AA); cv2.circle(L, (250, 470), int(112 * sc), MINT, 9, AA)
    glow(L, 250, 470, int(135 * sc), MINT, 0.25 * pL)
    sh_x = int(250 - 50 * sc); sh_y = int(470 - 62 * sc)
    rrect(L, sh_x, sh_y, int(250 + 50 * sc), int(470 + 62 * sc), 8, fill=PAPER, line=INK, th=4)
    for q in range(2): cv2.line(L, I(250 - 30 * sc, 470 - 30 * sc + q * 22 * sc), I(250 + 30 * sc - q * 12, 470 - 30 * sc + q * 22 * sc), GREYL, 6, AA)
    check(L, 250, 500, 56 * sc, MINT, 12, 1)
    sc2 = 1 + 0.22 * pR
    cv2.circle(L, (830, 470), int(112 * sc2), (30, 94, 77), -1, AA); cv2.circle(L, (830, 470), int(112 * sc2), GOLD, 9, AA)
    glow(L, 830, 470, int(135 * sc2), GOLD, 0.22 * pR)
    spark4(L, 830, 470, 78 * sc2, GOLD, TA * 20 * (0.2 + pR)); spark4(L, 905, 395, 24 * sc2, WHITE, 0); spark4(L, 765, 540, 18 * sc2, GOLD, 0)
    # Sprechblasen mit Fragezeichen
    for (x0, x1, tx, col, dt) in [(110, 400, 300, MINT, 0.0), (680, 970, 870, GOLD, 0.3)]:
        pq = pop(tQ + dt, 0.4)
        if pq > 0.02:
            oy = int((1 - pq) * 30)
            bubble(L, x0, 190 - oy, x1, 300 - oy, tx - 20, (222, 242, 238), DG)
            TXT.append(((x0 + x1) // 2, 247 - oy, "?", HEAD(max(int(80 * pq), 8)), DG if col == MINT else GOLDD2, "mm"))
    label("Und bei dir?", WHITE, bg, 1.0, 1060, 70)
    return L
SCENES = {1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10}
PATH = {2: [(3.0, 1.0, 540, 675), (4.3, 1.5, 650, 780), (5.4, 1.58, 650, 780), (6.3, 1.0, 540, 675)],
        4: [(2.0, 1.0, 540, 675), (3.0, 1.5, 330, 700), (3.7, 1.58, 330, 700), (4.4, 1.0, 540, 675)],
        7: [(6.0, 1.0, 540, 675), (7.2, 1.5, 540, 860), (8.2, 1.58, 540, 860), (9.0, 1.0, 540, 675)]}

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
        pts = {1: [0.0, 1.5, 4.3, 5.8], 2: [0.6, 3.5, 4.6, 5.5], 3: [0.9, 2.4, 4.7], 4: [1.0, 3.2, 3.9, 5.2], 5: [0.7, 1.3, 2.4], 6: [1.2, 3.4, 5.2], 7: [2.0, 4.0, 5.6, 7.4, 8.0], 8: [1.8, 3.0, 4.5, 5.4], 9: [0.6, 1.9, 3.6, 5.8], 10: [1.0, 2.2, 4.6, 6.2]}
        if len(sys.argv) > 2: pts = {int(a.split(":")[0]): [float(x) for x in a.split(":")[1].split(",")] for a in sys.argv[2:]}
        for i, tl in pts.items():
            for t in tl: cv2.imwrite(f"stills/s{i}_{t}.png", cv2.cvtColor(frame(i, t), cv2.COLOR_RGB2BGR))
    else:
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS),
            "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "stumm.mp4"], stdin=subprocess.PIPE)
        for i in range(1, NS + 1):
            for f in range(int(FPS * DUR[i - 1])):
                proc.stdin.write(frame(i, (f / FPS - A0) * K).tobytes())
        proc.stdin.close(); proc.wait(); print("fertig", sum(DUR))
