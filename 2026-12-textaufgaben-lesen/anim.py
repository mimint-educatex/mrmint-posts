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

TA = 0.0
def rtext(L, s, font, col, cx, cy, ang, alpha=1.0, xs=1.0):
    w = int(font.getlength(s)) + 30; h = int(font.size * 1.6)
    t = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    d.text((w // 2, h // 2), s, font=font, fill=tuple(col) + (int(255 * alpha),), anchor="mm")
    if xs < 0.999: t = t.resize((max(int(w * xs), 1), h), Image.LANCZOS)
    t = t.rotate(-ang, expand=True, resample=Image.BICUBIC)
    im = Image.fromarray(L); im.paste(t.convert("RGB"), (int(cx - t.width / 2), int(cy - t.height / 2)), t.split()[3]); return np.array(im)
def plabel(L, s, y, t0, bg=WHITE):
    p = pop(t0, 0.3)
    if p <= 0: return
    f = BODY(52, "SemiBold"); w = int(f.getlength(s)) + 90; oy = int((1 - p) * 26)
    pc = fade(DG, bg, p)
    rrect(L, 540 - w // 2, y - 46 + oy, 540 + w // 2, y + 46 + oy, 40, fill=pc, line=None)
    TXT.append((540, y + 3 + oy, s, f, fade(WHITE, pc, p), "mm"))
def blend(L, fn, a):
    if a <= 0: return L
    L2 = L.copy(); fn(L2); return cv2.addWeighted(L2, min(a, 1), L, 1 - min(a, 1), 0)
def back(t): # ease out with overshoot
    t = min(max(t, 0), 1); c = 1.70158; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
# ============ Szene 1: Typo-Duell Rechnen gegen Lesen ============
GL_A = [("3", 150, 1000, 40, 90), ("+", 900, 900, 55, 70), ("7", 300, 640, 35, 80), ("=", 830, 520, 45, 64), ("12", 600, 1100, 50, 70), ("-", 110, 520, 38, 76),
        ("5", 470, 330, 60, 66), ("x", 960, 330, 48, 72), ("9", 740, 800, 52, 80), ("4", 90, 880, 36, 64), ("8", 880, 1040, 44, 74), ("6", 250, 1120, 41, 68)]
GL_B = ["e", "l", "s", "n", "a", "t", "i", "r", "ä", "u", "o", "f"]
def s1(L):
    bg = DG
    tL = T(1, "Leseaufgaben")
    for k, (g, x, y0, sp, sz) in enumerate(GL_A):
        fr = ((y0 - 130 - TA * sp) % 1040) / 1040.0
        al = math.sin(math.pi * fr) ** 0.8 * 0.5
        sw = TA >= tL
        ch = GL_B[k] if sw else g
        col = fade(GOLD, bg, al * 0.8) if sw else fade(MINT, bg, al)
        TXT.append((x + 14 * math.sin(TA * 1.3 + k), 130 + fr * 1040, ch, HEAD(sz), col, "mm"))
    headline(bg, WHITE, ["Textaufgaben"], 200, 100, [-1.0])
    pu = ease((TA - T(1, "Textaufgaben")) / 0.8)
    if pu > 0: cv2.line(L, (84, 322), (84 + int(650 * pu), 322), GOLD, 10, AA)
    e = ease((TA - tL) / 0.4)
    wob = 0.0
    if 3.8 < TA < tL: wob = 7 * math.sin((TA - 3.8) * 40) * ((TA - 3.8) / (tL - 3.8))
    bob = 8 * math.sin(TA * 2.2)
    colR = fade(WHITE, bg, 1.0) if e <= 0 else fade(WHITE, bg, 1 - 0.92 * e)
    TXT.append((540 + wob, 750 + bob, "Rechnen", HEAD(180), colR, "mm"))
    if e > 0:
        b = back((TA - tL) / 0.45); sz = int(230 * (0.7 + 0.3 * b))
        TXT.append((540, 750, "Lesen", HEAD(sz), fade(GOLD, bg, min(e * 2, 1)), "mm"))
        ps = pop(tL, 0.25) * (1 - pop(tL + 0.4, 0.3))
        if ps > 0: sparks(L, 540, 750, 385, GOLD, 14, ps, TA * 0.3)
        if TA > tL + 0.5:
            sparks(L, 540, 750, 395, GOLD, 14, 0.5 + 0.5 * math.sin(TA * 6), TA * 0.2)
    return L
# ============ Szene 2: Etikett-Schild an der Schnur ============
def s2(L):
    bg = WHITE
    te = T(2, "Etikett:"); tk = T(2, "kann"); tr_ = T(2, "rechnen.")
    cv2.circle(L, (540, 700), 430, (234, 246, 244), -1, AA)
    px, py = 540, 380
    if TA < te: th = 2.0 * math.sin(TA * 5); xs = 0.05 + 0.01 * math.sin(TA * 6)
    else:
        s = TA - te; th = 9 * math.exp(-3.0 * s) * math.cos(8.0 * s)
        fl = back(s / 0.7); xs = min(max(fl, 0.05), 1.0) if fl <= 1 else 1 - 0.0 * (fl - 1)
        xs = max(min(abs(math.cos(math.pi / 2 * (1 - fl))), 1.0), 0.05) if s < 0.9 else 1.0
    if TA > tk + 0.45:
        s2_ = TA - tk - 0.45; th += 5 * math.exp(-4 * s2_) * math.sin(15 * s2_)
    cv2.line(L, (px, 125), (px, py), DG, 8, AA)
    pts = np.array([tr(px, py, th, x * xs, y) for x, y in rpts(-340, 160, 340, 490, 50)], np.int32)
    for sx in (-140, 140):
        a = tr(px, py, th, sx * xs, 175); cv2.line(L, (px, py), (int(a[0]), int(a[1])), DG, 6, AA)
    cv2.fillPoly(L, [pts], PAPER, AA); cv2.polylines(L, [pts], True, DG, 10, AA)
    if xs > 0.3:
        h = tr(px, py, th, 0, 215); cv2.circle(L, (int(h[0]), int(h[1])), 16, bg, -1, AA); cv2.circle(L, (int(h[0]), int(h[1])), 16, DG, 6, AA)
    cv2.circle(L, (px, py), 19, GOLD, -1, AA); cv2.circle(L, (px, py), 19, DG, 5, AA)
    c = tr(px, py, th, 0, 345)
    if xs > 0.4: L = rtext(L, "Rechnen?", HEAD(112), DG, c[0], c[1], th, 1.0, xs)
    ps = ease((TA - tk) / 0.9)
    if ps > 0:
        a = tr(px, py, th, -270, 345); b = tr(px, py, th, -270 + 540 * ps, 345)
        cv2.line(L, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), RED, 18, AA)
    return L
# ============ Szene 3: Balken Sprache und Lesen ============
def s3(L):
    base = 960
    tg = T(3, "Sprachkompetenz")
    bars = [(330, "Sprache", 560, MINT, tg), (850, "Lesen", 330, DG, tg + 0.55)]
    for cx, name, hg, col, t0 in bars:
        e = ease((TA - t0) / 1.0); h = 34 + (hg - 34) * e
        rrect(L, cx - 110, base - int(h), cx + 110, base, min(26, int(h) // 2), fill=col, line=INK, th=5)
        lab(cx, base + 62, name, 46, INK)
    cv2.line(L, (80, base), (1000, base), INK, 8, AA)
    pg = ease((TA - T(3, "enger")) / 0.4)
    if pg > 0:
        e = ease((TA - tg) / 1.0); h = 34 + (560 - 34) * e
        rrect(L, 330 - 124, base - int(h) - 14, 330 + 124, base + 8, 30, line=fade(GOLD, WHITE, pg), th=11)
    pd = ease((TA - 6.2) / 0.7)
    if pd > 0:
        ytop = base - 560; xe = int(450 + (960 - 450) * pd)
        for x in range(462, xe, 40): cv2.line(L, (x, ytop), (min(x + 22, xe), ytop), GOLDD, 7, AA)
        if pd > 0.7:
            q = ease((pd - 0.7) / 0.3); y1 = base - 330; y2 = int(y1 + (ytop - y1) * q)
            arrow(L, (850, y1 - 6), (850, y2 + 22), GOLDD, 9, 30)
    return L
# ============ Szene 4: drei Figuren mit Fragezeichen ============
def s4(L):
    bg = WHITE
    tw = T(4, "schwer"); ta_ = T(4, "aller")
    xs = [210, 540, 870]; cols = [MINT, DG, (112, 198, 190)]
    pc = pop(tw, 0.45)
    if pc > 0:
        oy = int((1 - pc) * -80) + int(6 * math.sin(TA * 2))
        rrect(L, 160, 200 + oy, 920, 545 + oy, 20, fill=PAPER, line=INK, th=5)
        for k in range(7):
                y = 250 + k * 44 + oy; xe = 880 - (k * 53 % 130)
                x = 200
                while x < xe:
                    w = 20 + (x * 7 + k * 31) % 46
                    cv2.line(L, (x, y), (min(x + w, xe), y), GREY if k % 2 else GREYL, 6, AA); x += w + 14
    for k, (x, c) in enumerate(zip(xs, cols)):
        by = int(6 * math.sin(TA * 2.2 + k * 1.3))
        person(L, x, 935 + by, 150, c)
    pg = ease((TA - (ta_ + 1.0)) / 0.8)
    if pg > 0: rrect(L, 50, 585, 1030, 1050, 60, line=fade(MINT, WHITE, pg), th=7)
    for k, x in enumerate(xs):
        p = back((TA - (ta_ + 0.25 * k)) / 0.4)
        if TA < ta_ + 0.25 * k: continue
        r = int(56 * p); cy = 655 + int(7 * math.sin(TA * 3 + k)) 
        cv2.circle(L, (x, cy), r, GOLD, -1, AA); cv2.circle(L, (x, cy), r, GOLDD, 6, AA)
        TXT.append((x, cy + 3, "?", HEAD(max(int(82 * p), 8)), DG, "mm"))
    plabel(L, "Alle", 1118, T(4, "aller") - 0.1)
    return L
# ============ Szene 5: Buch mit Lesezeichen ============
def s5(L):
    t0 = T(5, "Bildungsplan"); pw = 430; y0, y1 = 290, 1040
    p = ease((TA - t0) / 1.0)
    bob = int(7 * math.sin(TA * 1.8)); y0 += bob; y1 += bob
    sx = 540 - pw / 2 + pw / 2 * p; phi = math.pi * p; cs = math.cos(phi)
    # Rueckseite rechts (Seite)
    rrect(L, int(sx), y0, int(sx + pw), y1, 10, fill=PAPER, line=INK, th=6)
    if p > 0.45:
        e = lambda k: ease((TA - (1.2 + 0.14 * k)) / 0.5)
        for k in range(9):
            yy = y0 + 100 + k * 72; xe = int(sx + pw - 76 - (k % 3) * 40); xs_ = int(sx + 44)
            f = e(k)
            if f > 0: cv2.line(L, (xs_, yy), (xs_ + int((xe - xs_) * f), yy), GREY, 7, AA)
        tg = T(5, "aller")
        gp = ease((TA - tg) / 0.4)
        if gp > 0:
            yy = y0 + 100 + 5 * 72; gl = 0.7 + 0.3 * math.sin(TA * 7)
            L = blend(L, lambda Z: cv2.rectangle(Z, (int(sx + 20), yy - 28), (int(sx + pw - 20), yy + 28), GOLD, -1, AA), gp * gl)
            cv2.line(L, (int(sx + 44), yy), (int(sx + pw - 76 - (5 % 3) * 40), yy), INK, 9, AA)
    # Lesezeichen auf Seite
    rx = int(sx + pw - 34)
    cv2.rectangle(L, (rx - 18, y0 + 2), (rx + 18, y1 - 8), GOLD, -1, AA)
    cv2.polylines(L, [np.array([(rx - 18, y0 + 2), (rx - 18, y1 + 55), (rx, y1 + 30), (rx + 18, y1 + 55), (rx + 18, y0 + 2)], np.int32)], False, GOLDD, 4, AA)
    cv2.fillPoly(L, [np.array([(rx - 17, y1), (rx - 17, y1 + 52), (rx, y1 + 28), (rx + 17, y1 + 52), (rx + 17, y1)], np.int32)], GOLD, AA)
    if cs > 0.02:  # Deckel
        d = int(22 * math.sin(phi)); ex = int(sx + pw * cs)
        cov = np.array([(int(sx), y0), (ex, y0 + d), (ex, y1 - d), (int(sx), y1)], np.int32)
        cv2.fillPoly(L, [cov], DG, AA); cv2.polylines(L, [cov], True, INK, 6, AA)
        wcol = fade(WHITE, DG, 0.9)
        if cs > 0.15:
            bx0 = int(sx + 50 * cs); cv2.fillPoly(L, [np.array([(int(sx), y0 + 40 * 0), (int(sx + 46 * cs), y0 + int(d * 0.2)), (int(sx + 46 * cs), y1 - int(d * 0.2)), (int(sx), y1)], np.int32)], MINT, AA)
            for k, (a, b) in enumerate([(110, 330), (110, 250)]):
                cv2.line(L, (int(sx + 90 * cs), y0 + 160 + k * 50), (int(sx + 330 * cs * (b / 330 if k else 1)), y0 + 160 + k * 50 + int(d * 0.1)), wcol, 12, AA)
    else:
        ex = int(sx + pw * cs)
        cov = np.array([(int(sx), y0 + int(22 * math.sin(phi))), (ex, y0 + int(22 * math.sin(phi))), (ex, y1 - int(22 * math.sin(phi))), (int(sx), y1 - int(22 * math.sin(phi)))], np.int32)
    if cs <= 0.02:  # linke Seite
        wl = pw * (-cs); d = int(22 * math.sin(phi))
        lp = np.array([(int(sx - wl), y0 + d), (int(sx), y0), (int(sx), y1), (int(sx - wl), y1 - d)], np.int32)
        cv2.fillPoly(L, [lp], PAPER, AA); cv2.polylines(L, [lp], True, INK, 6, AA)
        if wl > pw * 0.9:
            cv2.rectangle(L, (int(sx - wl + 40), y0 + 50), (int(sx - 40), y0 + 100), (214, 240, 236), -1, AA)
            cv2.line(L, (int(sx - wl + 60), y0 + 75), (int(sx - 150), y0 + 75), MINT, 9, AA)
            for k in range(8):
                yy = y0 + 170 + k * 72; xe = int(sx - 44 - (k % 3) * 40)
                f = ease((TA - (1.0 + 0.12 * k)) / 0.5)
                if f > 0: cv2.line(L, (int(sx - wl + 44), yy), (int(sx - wl + 44) + int((xe - sx + wl - 44) * f), yy), GREY, 7, AA)
    # Registerreiter bei "Faecher"
    tf = T(5, "Fächer.")
    for k, c in enumerate([MINT, GOLD, DG, (112, 198, 190), (210, 150, 60)]):
        q = back((TA - (tf + 0.1 * k)) / 0.3)
        if TA < tf + 0.1 * k: continue
        ty = y0 + 70 + k * 125; wdt = int(52 * q)
        rrect(L, int(sx + pw) - 14, ty, int(sx + pw) + wdt, ty + 80, 14, fill=c, line=INK, th=4)
    plabel(L, "Alle Fächer", 1130, T(5, "aller") - 0.1)
    return L
# ============ Szene 6: Textzeile mit Marker ============
def marker(L, tx, ty, a=-38):
    w = 150
    cx = tx + math.cos(math.radians(a)) * (w / 2 + 16); cy = ty + math.sin(math.radians(a)) * (w / 2 + 16)
    rpoly(L, cx, cy, w, 44, a, GOLD, INK, 5)
    rpoly(L, *tr(cx, cy, a, -w / 2 - 4, 0), 36, 30, a, DG, INK, 4)
    rpoly(L, *tr(cx, cy, a, w / 2 - 28, 0), 60, 44, a, DG, None)
def s6(L):
    f = BODY(60, "Medium")
    rrect(L, 90, 175, 990, 1166, 26, fill=WHITE, line=INK, th=6)
    X = 190; ys = [420, 530, 640, 810]
    rows = ["Lena hat 24 Äpfel.", "Sie ist 11 Jahre alt.", "Sie gibt 9 Äpfel ab.", "Wie viele Äpfel bleiben?"]
    for y, s in zip(ys, rows): TXT.append((X, y, s, f, INK, "lm"))
    cv2.line(L, (X, 725), (X + 680, 725), GREYL, 3, AA)
    tu = T(6, "unterstreichen,"); tf_ = T(6, "finden"); tz = T(6, "markieren.")
    uy = ys[3] + 44
    pu = ease((TA - tu) / 0.95); qw = int(f.getlength(rows[3]))
    if pu > 0: cv2.line(L, (X, uy), (X + int(qw * pu), uy), GOLD, 16, AA)
    pin = ease((TA - tf_) / 0.5)
    if pin > 0 and TA < tu + 1.0:
        tip = (X + qw * pu, uy) if TA >= tu else (X - 10 - 60 * (1 - pin), uy + 110 * (1 - pin))
        marker(L, tip[0], tip[1], 35)
    elif TA >= tu + 1.0 and TA < tu + 1.7:
        q = ease((TA - tu - 1.0) / 0.7); marker(L, X + qw + 120 * q, uy + 120 * q, 35)
    for k, (row, pre, num) in enumerate([(0, "Lena hat ", "24"), (2, "Sie gibt ", "9")]):
        t0 = tz + k * 0.55
        q = ease((TA - t0) / 0.5)
        if q > 0:
            cx = X + f.getlength(pre) + f.getlength(num) / 2; cy = ys[row] + 2
            rx_ = f.getlength(num) / 2 + 24
            cv2.ellipse(L, (int(cx), int(cy)), (int(rx_), 48), 0, -100, -100 + 360 * q, MINT, 8, AA)
            if q < 1:
                an = math.radians(-100 + 360 * q); ex_, ey_ = rx_ * math.cos(an), 48 * math.sin(an)
                marker(L, cx + ex_, cy + ey_, math.degrees(math.atan2(ey_, ex_)))
    plabel(L, "Frage zuerst", 1010, T(6, "Frage") - 0.1)
    return L
# ============ Szene 7: Figur mit Sprechblase ============
def mini(L, cx, cy, a):
    # kleine Erzaehl-Szene: eine Figur reicht drei Aepfel (Punkte) an die andere weiter
    def draw(Z):
        person(Z, cx - 320, cy + 60, 100, DG); person(Z, cx + 320, cy + 60, 100, MINT)
        for k in range(3):
            t0 = T(7, "erzählen") + 0.9 + 0.5 * k
            q = ease((TA - t0) / 0.5)
            x = lerp(cx - 200 + 64 * k, cx + 90 + 64 * k, q); y = (cy + 80) - 110 * math.sin(math.pi * q)
            cv2.circle(Z, (int(x), int(y)), 30, GOLD, -1, AA); cv2.circle(Z, (int(x), int(y)), 30, GOLDD, 6, AA)
    return blend(L, draw, a)
def s7(L):
    tz = T(7, "erzählen"); ta_ = T(7, "Aufgabe")
    by = int(6 * math.sin(TA * 2))
    person(L, 300, 900 + by, 150, DG)
    g = ease((TA - tz) / 0.8)
    pb = back((TA + 0.3) / 0.5)
    x0 = lerp(170, 110, g); y0 = lerp(400, 230, g); x1 = lerp(560, 970, g); y1 = 640
    if TA > -0.3:
        s = max(pb, 0.05) if g <= 0 else 1
        cxm, cym = (x0 + x1) / 2, (y0 + y1) / 2
        hw, hh = (x1 - x0) / 2 * s, (y1 - y0) / 2 * s
        bubble(L, int(300 - 130 * s + (x0 - 170) * 0 if False else cxm - hw), int(cym - hh), int(cxm + hw), int(cym + hh), 280, (214, 240, 236), DG)
        cx, cy = int(cxm), int(cym)
        if TA < ta_:
            for k in range(3):
                dy = int(-12 * max(math.sin(TA * 6 - k * 0.8), 0)); cv2.circle(L, (cx - 56 + k * 56, cy + dy), 14, DG, -1, AA)
        else:
            a = 1 - ease((g - 0.6) / 0.35) if g > 0 else 1.0
            zp = back((TA - ta_) / 0.4)
            if a > 0:
                def zet(Z):
                    ww, hh2 = int(130 * (1 + 0.6 * g)), int(160 * (1 + 0.6 * g))
                    rrect(Z, cx - ww // 2, cy - hh2 // 2, cx + ww // 2, cy + hh2 // 2, 12, fill=PAPER, line=INK, th=5)
                    for k in range(4): cv2.line(Z, (cx - ww // 2 + 20, cy - hh2 // 2 + 34 + k * 30), (cx + ww // 2 - 20 - (k % 2) * 30, cy - hh2 // 2 + 34 + k * 30), GREY, 6, AA)
                L = blend(L, zet, a * min(zp, 1))
            m = ease((g - 0.75) / 0.25)
            if m > 0: L = mini(L, cx, cy, m)
    plabel(L, "Eigene Worte", 1110, T(7, "eigenen") - 0.1)
    return L
# ============ Szene 8: Heft mit Skizze ============
RS = np.random.RandomState(11)
def mkoff(c=18, n=96):
    ct = RS.uniform(-1, 1, (c + 1, 2)); ct[-1] = ct[0]; xs = np.linspace(0, c, n, endpoint=False)
    return np.stack([np.interp(xs, np.arange(c + 1), ct[:, 0]), np.interp(xs, np.arange(c + 1), ct[:, 1])], 1)
OFF1 = mkoff(); OFF2 = mkoff(); SCR = RS.uniform(0, 1, (6, 4))
def perim(x0, y0, x1, y1, n=96):
    pts = []; per = 2 * ((x1 - x0) + (y1 - y0))
    for k in range(n):
        d = per * k / n
        if d < x1 - x0: pts.append((x0 + d, y0))
        elif d < (x1 - x0) + (y1 - y0): pts.append((x1, y0 + d - (x1 - x0)))
        elif d < 2 * (x1 - x0) + (y1 - y0): pts.append((x1 - (d - (x1 - x0) - (y1 - y0)), y1))
        else: pts.append((x0, y1 - (d - 2 * (x1 - x0) - (y1 - y0))))
    return pts
def wob(pts, off, amp, upto=1.0):
    n = max(int(len(pts) * upto), 2)
    return np.array([(x + off[i % len(off), 0] * amp, y + off[i % len(off), 1] * amp) for i, (x, y) in enumerate(pts[:n])], np.int32)
def s8(L):
    rrect(L, 100, 180, 980, 1050, 22, fill=WHITE, line=INK, th=6)
    def gc(y): return fade((222, 234, 232), WHITE, 1 - min(max((y - 520) / 260.0, 0), 1))
    for x in range(145, 980, 45):
        for y in range(215, 990, 45): cv2.line(L, (x, y), (x, y + 45), gc(y + 22), 2, AA)
    for y in range(225, 1030, 45): cv2.line(L, (118, y), (962, y), gc(y), 2, AA)
    for x in range(150, 960, 70):
        cv2.circle(L, (x, 180), 11, (60, 70, 68), -1, AA); cv2.line(L, (x, 160), (x, 195), (90, 100, 98), 6, AA)
    tq = T(8, "Qualität:")
    q = ease((TA - tq) / 0.8)
    cx, cy, w, h = 540, 500, 400, 250
    P = perim(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
    if q > 0:
        cv2.fillPoly(L, [np.array(P, np.int32)], fade((214, 240, 236), WHITE, q), AA)
    amp = 14 * (1 - q)
    if q < 1:
        a2 = fade(GREY, WHITE, 1 - q)
        cv2.polylines(L, [wob(P, OFF2, amp * 1.4)], True, a2, 4, AA)
        for s in SCR[:4]:
            x0 = cx - w / 2 + s[0] * w; y0 = cy - h / 2 + s[1] * h
            cv2.line(L, (int(x0), int(y0)), (int(x0 + 80 * (s[2] - 0.5)), int(y0 + 70 * (s[3] - 0.5))), fade(GREY, WHITE, 1 - q), 5, AA)
    cv2.polylines(L, [wob(P, OFF1, amp)], True, INK, 7, AA)
    if q > 0:
        c = fade(DG, WHITE, q)
        for (a, b) in [((cx - w / 2, cy - h / 2 - 34), (cx + w / 2, cy - h / 2 - 34)), ((cx + w / 2 + 34, cy - h / 2), (cx + w / 2 + 34, cy + h / 2))]:
            cv2.line(L, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), c, 5, AA)
            for pnt in (a, b):
                d = (0, 14) if a[1] == b[1] else (14, 0)
                cv2.line(L, (int(pnt[0] - d[0]), int(pnt[1] - d[1])), (int(pnt[0] + d[0]), int(pnt[1] + d[1])), c, 5, AA)
        TXT.append((cx, cy - h / 2 - 66, "8 m", BODY(46, "SemiBold"), fade(DG, WHITE, q), "mm"))
        TXT.append((cx + w / 2 + 90, cy, "5 m", BODY(46, "SemiBold"), fade(DG, WHITE, q), "mm"))
    # krakelige Variante unten
    tz0 = T(8, "zeichnen") - 0.25; pz = ease((TA - tz0) / 1.0)
    cx2, cy2 = 540, 860
    P2 = perim(cx2 - w / 2, cy2 - h / 2, cx2 + w / 2, cy2 + h / 2)
    if pz > 0:
        cv2.polylines(L, [wob(P2, OFF2, 16, pz)], False, (90, 100, 98), 6, AA)
        for s in SCR[:3]:
            if pz > 0.6:
                x0 = cx2 - w / 2 + s[0] * w; y0 = cy2 - h / 2 + s[1] * h
                cv2.line(L, (int(x0), int(y0)), (int(x0 + 120 * (s[2] - 0.5)), int(y0 + 90 * (s[3] - 0.5))), GREY, 5, AA)
    tn = T(8, "noch")
    pc = ease((TA - tn) / 0.9)
    if pc > 0: cross(L, cx2, cy2, 150, pc, 20, RED)
    plabel(L, "Gute Skizze", 1128, tq - 0.1)
    return L
# ============ Szene 9: Werkzeugkasten ============
def tcol(k):
    t0 = T(9, "Ausprobieren") + 0.25 * k; e = ease((TA - t0) / 0.4)
    return fade(MINT, (214, 220, 218), e), e
def s9(L):
    # Werkzeuge hinter dem Kasten
    c0, e0 = tcol(0)
    ang = 5; cx, cy = 330, 670
    rpoly(L, cx, cy, 38, 330, ang, c0, INK, 5)
    hp = tr(cx, cy, ang, 24, -172); rpoly(L, hp[0], hp[1], 150, 66, ang, c0, INK, 5)
    c1, e1 = tcol(1); cx, cy = 540, 670; ang = -4
    rpoly(L, cx, cy, 38, 330, ang, c1, INK, 5)
    hp = tr(cx, cy, ang, 0, -190); cv2.circle(L, (int(hp[0]), int(hp[1])), 62, c1, -1, AA); cv2.circle(L, (int(hp[0]), int(hp[1])), 62, INK, 5, AA)
    nt = np.array([tr(hp[0], hp[1], ang, dx, dy) for dx, dy in [(-24, -90), (24, -90), (24, -8), (-24, -8)]], np.int32)
    cv2.fillPoly(L, [nt], WHITE, AA)
    for sx_ in (-24, 24):
        a_ = tr(hp[0], hp[1], ang, sx_, -58); b_ = tr(hp[0], hp[1], ang, sx_, -8)
        cv2.line(L, (int(a_[0]), int(a_[1])), (int(b_[0]), int(b_[1])), INK, 5, AA)
    cv2.circle(L, (int(hp[0]), int(hp[1])), 62, INK, 5, AA) if False else None
    c2, e2 = tcol(2); cx, cy = 750, 670; ang = 4
    rpoly(L, cx, cy, 16, 330, ang, (170, 178, 176), INK, 4)
    hp = tr(cx, cy, ang, 0, -110); rpoly(L, hp[0], hp[1], 70, 170, ang, c2, INK, 5)
    for e, (x, y) in ((e0, (350, 500)), (e1, (540, 470)), (e2, (750, 540))):
        if 0 < e < 1: sparks(L, x, y, 80, GOLD, 8, e, 0.3)
    # Kasten
    rrect(L, 230, 800, 850, 1060, 28, fill=DG, line=INK, th=6)
    rrect(L, 230, 800, 850, 850, 22, fill=MINT, line=INK, th=6)
    for x in (360, 720): rrect(L, x - 28, 820, x + 28, 896, 8, fill=GOLD, line=INK, th=4)
    cv2.line(L, (260, 975), (820, 975), fade(MINT, DG, 0.5), 5, AA)
    # Fragezeichen
    tq = T(9, "Trick") ; p = back((TA - tq) / 0.45)
    if TA >= tq:
        r = 84
        bl = 1.0
        if 2.88 <= TA < 3.75: bl = 0.5 + 0.5 * math.cos((TA - 2.88) / 0.42 * 2 * math.pi)
        sc = p * (0.75 + 0.25 * bl)
        cy_ = 330 + int(8 * math.sin(TA * 3))
        col1 = fade(GOLD, WHITE, 0.25 + 0.75 * bl); col2 = fade(GOLDD, WHITE, 0.25 + 0.75 * bl)
        cv2.circle(L, (540, cy_), int(r * sc), col1, -1, AA); cv2.circle(L, (540, cy_), int(r * sc), col2, 7, AA)
        TXT.append((540, cy_ + 4, "?", HEAD(max(int(120 * sc), 8)), fade(DG, WHITE, 0.25 + 0.75 * bl), "mm"))
    plabel(L, "Ausprobieren", 1125, T(9, "Ausprobieren") - 0.1)
    return L
# ============ Szene 10: Textaufgaben-Karte mit Gedankenwolke ============
def s10(L):
    bg = DG
    headline(bg, WHITE, ["Und bei dir?"], 170, 110, [-1.0])
    ang = -3 + 1.2 * math.sin(TA * 1.5); cx, cy = 540, 860 + int(6 * math.sin(TA * 1.8))
    rpoly(L, cx + 12, cy + 14, 640, 560, ang, fade(INK, bg, 0.5), None)
    rpoly(L, cx, cy, 640, 560, ang, PAPER, WHITE, 6)
    for k in range(8):
        a = tr(cx, cy, ang, -255, -200 + k * 56 + (0 if k else -0)); wd = 510 - (k % 3) * 90 - (110 if k == 7 else 0)
        b = tr(cx, cy, ang, -255 + wd, -200 + k * 56)
        cv2.line(L, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), GREY if k == 0 else (190, 200, 197), 11 if k == 0 else 9, AA)
    tp = T(10, "angestarrt")
    pulse_ = 0.0
    if tp <= TA < tp + 0.9: pulse_ = 0.10 * math.sin((TA - tp) / 0.3 * 2 * math.pi)
    pc = back((TA - 1.0) / 0.5)
    if TA >= 1.0:
        sc = max(pc, 0.02) * (1 + pulse_); ccx, ccy = 600, 440 + int(6 * math.sin(TA * 2.2))
        for (dx, dy, r) in [(-120, 20, 78), (-40, -34, 92), (60, -40, 96), (140, 6, 80), (10, 36, 90)]:
            cv2.circle(L, (int(ccx + dx * sc), int(ccy + dy * sc)), int(r * sc), MINT, -1, AA)
        for (dx, dy, r) in [(-120, 20, 78), (-40, -34, 92), (60, -40, 96), (140, 6, 80), (10, 36, 90)]:
            cv2.circle(L, (int(ccx + dx * sc), int(ccy + dy * sc)), max(int(r * sc) - 9, 1), (232, 246, 244), -1, AA)
        for (dx, dy, r) in [(-120, 20, 78), (-40, -34, 92), (60, -40, 96), (140, 6, 80), (10, 36, 90)]:
            cv2.circle(L, (int(ccx + dx * sc), int(ccy + dy * sc)), max(int(r * sc) - 12, 1), (232, 246, 244), -1, AA)
        for (dx, dy, r) in [(-100, 125, 26), (-150, 175, 16)]:
            cv2.circle(L, (int(ccx + dx * sc), int(ccy + dy * sc)), int(r * sc), MINT, -1, AA); cv2.circle(L, (int(ccx + dx * sc), int(ccy + dy * sc)), max(int(r * sc) - 6, 1), (232, 246, 244), -1, AA)
        TXT.append((ccx + 10, ccy + 4, "?", HEAD(max(int(170 * sc), 8)), DG, "mm"))
    return L

STILLS = {1: [0.0, 1.0, 2.8, 4.0, 4.3, 5.8], 2: [0.1, 2.2, 2.35, 2.5, 3.6, 4.3], 3: [0.1, 2.3, 3.5, 4.5, 5.5, 6.8, 7.5], 4: [0.1, 1.4, 3.7, 4.2, 5.2, 6.5], 5: [0.1, 0.7, 1.5, 3.5, 7.5, 8.2],
          6: [0.1, 2.3, 3.5, 4.3, 5.2, 5.6, 6.2], 7: [0.1, 1.0, 2.5, 4.0, 4.6, 5.6], 8: [0.1, 1.5, 2.3, 3.0, 4.6, 6.0, 7.2], 9: [0.1, 1.5, 3.0, 3.6, 4.2, 5.2], 10: [0.1, 1.5, 3.0, 3.4]}
SCENES = {1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10}
PATH = {3: [(3.7, 1.0, 540, 675), (4.6, 1.5, 340, 720), (6.2, 1.55, 330, 720), (7.1, 1.0, 540, 675)],
        6: [(2.5, 1.0, 540, 675), (3.3, 1.45, 540, 690), (4.7, 1.5, 548, 690), (5.35, 1.0, 540, 675)],
        8: [(1.9, 1.0, 540, 675), (2.6, 1.55, 575, 490), (3.3, 1.6, 575, 480), (4.0, 1.0, 540, 675)]}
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
