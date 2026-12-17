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

# ================= Vor dem Referendariat: Szenen =================
def note(L, cx, cy, w, h, title, sub, col, p=1.0):
    rrect(L, cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2, 18, fill=fade((226, 244, 240), WHITE, p), line=fade(col, WHITE, p), th=5)
    TXT.append((cx, cy - 18, title, HEAD(40), fade(DG, WHITE, p), "mm"))
    TXT.append((cx, cy + 32, sub, BODY(30, "SemiBold"), fade(col, WHITE, p), "mm"))
def s1(L):
    bg = DG
    headline(bg, WHITE, ["Vor dem", "Referendariat"], 185, 88, [-1.0, -0.9], lh=106)
    school(L, 790, 905, 3.0)
    person(L, 300, 1000, 105, MINT)
    for k in range(3):
        t = TA * 2.2 + k * 2.1
        cv2.circle(L, (390 + k * 36, 880 - k * 38), 7 + k * 5, fade(WHITE, DG, 0.55 + 0.4 * math.sin(t)), -1, AA)
    qy = 640 + int(10 * math.sin(TA * 3))
    TXT.append((520, qy, "?", HEAD(150), GOLD, "mm"))
    pb = ease((TA - T(1, "Referendariat") + 0.2) / 0.4)
    if pb > 0:
        cv2.line(L, (300, 880), (300 + int(300 * pb), 880 - int(80 * pb)), (90, 150, 135), 4, AA)
    return L
def s2(L):
    bg = WHITE
    tb = T(2, "Bachelornote"); tm = T(2, "Masternote"); ta_ = T(2, "Abschlussprüfung")
    xs = [(250, tb, "Bachelor", "Note 1", MINT), (540, tm, "Master", "Note 2", (68, 130, 160)), (830, ta_, "Abschluss", "im Referendariat", GOLDD)]
    tl = T(2, "Leistungszahl")
    for x, t0, a, b, col in xs:
        p = ease((TA - t0 + 0.15) / 0.35)
        if p <= 0: continue
        oy = int((1 - p) * -70)
        note(L, x, 330 + oy, 240, 140, a, "", col, p)
        e = ease((TA - t0 - 0.35) / 0.7)
        cv2.line(L, (x, 410), (int(x + (540 - x) * e), int(410 + 190 * e)), fade(col, WHITE, p), 8, AA)
    pf = ease((TA - tl + 0.2) / 0.4)
    cv2.fillPoly(L, [np.array([(300, 640), (780, 640), (610, 800), (470, 800)], np.int32)], fade((214, 240, 236), WHITE, 0.3 + 0.7 * pf), AA)
    cv2.polylines(L, [np.array([(300, 640), (780, 640), (610, 800), (470, 800)], np.int32)], True, INK, 6, AA)
    cv2.rectangle(L, (500, 800), (580, 860), INK, -1)
    pz = ease((TA - tl) / 0.4)
    rrect(L, 270, 900, 810, 1040, 30, fill=fade(WHITE, WHITE, 1), line=fade(MINT, WHITE, pz), th=8)
    TXT.append((540, 970, "Leistungszahl", HEAD(66), fade(DG, WHITE, pz), "mm"))
    return L
def s3(L):
    bg = WHITE
    t10 = T(3, "zehnfach"); t20 = T(3, "zwanzigfach"); tz = T(3, "zusammen")
    cx, cy = 540, 560
    cv2.fillPoly(L, [np.array([(cx, cy + 20), (cx + 70, cy + 360), (cx - 70, cy + 360)], np.int32)], INK, AA)
    rrect(L, cx - 160, cy + 350, cx + 160, cy + 390, 12, fill=INK)
    sway = 3 * math.sin(TA * 2) * math.exp(-TA * 0.4)
    cv2.line(L, (cx - 330, int(cy - 20 + sway)), (cx + 330, int(cy - 20 - sway)), INK, 14, AA)
    for sx, label in ((cx - 330, "L"), (cx + 330, "R")):
        sy = int(cy - 20 + (sway if sx < cx else -sway))
        cv2.line(L, (sx, sy), (sx - 90, sy + 200), INK, 5, AA); cv2.line(L, (sx, sy), (sx + 90, sy + 200), INK, 5, AA)
        cv2.ellipse(L, (sx, sy + 205), (110, 20), 0, 0, 360, INK, -1, AA)
    pa = ease((TA - 0.3) / 0.4)
    pb = ease((TA - t10 + 0.5) / 0.4)
    pc = ease((TA - t20 + 0.4) / 0.4)
    sy = int(cy - 20 + sway) + 185
    ry = int(cy - 20 - sway) + 185
    if pb > 0:
        yb = sy - 90 + int((1 - pb) * -120)
        rrect(L, cx - 440, yb, cx - 330, yb + 90, 14, fill=MINT, line=INK, th=4)
        TXT.append((cx - 385, yb + 28, "10", HEAD(42), WHITE, "mm")); TXT.append((cx - 385, yb + 66, "Bachelor", BODY(22, "SemiBold"), WHITE, "mm"))
        rrect(L, cx - 320, yb, cx - 210, yb + 90, 14, fill=(68, 130, 160), line=INK, th=4)
        TXT.append((cx - 265, yb + 28, "10", HEAD(42), WHITE, "mm")); TXT.append((cx - 265, yb + 66, "Master", BODY(22, "SemiBold"), WHITE, "mm"))
    if pc > 0:
        yc = ry - 150 + int((1 - pc) * -120)
        rrect(L, cx + 240, yc, cx + 420, yc + 150, 14, fill=GOLD, line=INK, th=4)
        TXT.append((cx + 330, yc + 50, "20", HEAD(66), INK, "mm")); TXT.append((cx + 330, yc + 112, "Abschluss", BODY(26, "SemiBold"), INK, "mm"))
    pz = ease((TA - tz) / 0.4)
    if pz > 0:
        TXT.append((540, 1060, "10 + 10 = 20", HEAD(72), fade(DG, WHITE, pz), "mm"))
    return L
def s4(L):
    bg = WHITE
    rows = [(T(4, "ergibt") + 0.0, "2,0 x 10", "= 20", T(4, "20")), (T(4, "plus"), "1,5 x 10", "= 15", T(4, "15")), (T(4, "40,"), "2,0 x 20", "= 40", T(4, "40,"))]
    ys = [300, 470, 640]
    ti = [T(4, "Bachelor"), T(4, "Master"), T(4, "Abschluss")]
    for k in range(3):
        p = ease((TA - ti[k] - 0.1) / 0.4)
        if p > 0:
            TXT.append((250, ys[k], rows[k][1], HEAD(62), fade(INK, WHITE, p), "mm"))
        q = ease((TA - rows[k][3] + 0.1) / 0.3)
        if q > 0:
            TXT.append((700, ys[k], rows[k][2], HEAD(70), fade([MINT, (68, 130, 160), GOLDD][k], WHITE, q), "mm"))
    t75 = T(4, "75.")
    pl = ease((TA - T(4, "also") + 0.2) / 0.3)
    if pl > 0: cv2.line(L, (140, 740), (140 + int(800 * pl), 740), INK, 8, AA)
    p7 = ease((TA - t75 + 0.1) / 0.35)
    if p7 > 0:
        rrect(L, 330, 780, 750, 940, 28, fill=fade((214, 240, 236), WHITE, p7), line=fade(MINT, WHITE, p7), th=8)
        TXT.append((540, 860, "75", HEAD(112), fade(DG, WHITE, p7), "mm"))
    tj = T(4, "kleiner"); pj = ease((TA - tj + 0.2) / 0.4)
    if pj > 0:
        cv2.arrowedLine(L, (860, 1000), (860, 800), fade(MINT, WHITE, pj), 10, AA, tipLength=0.25)
        TXT.append((860, 1040, "besser", BODY(34, "SemiBold"), fade(DG, WHITE, pj), "mm"))
        TXT.append((220, 1040, "kleinere Zahl", BODY(34, "SemiBold"), fade(DG, WHITE, pj), "mm"))
    return L
def laptop(L, cx, cy, w, h, scr=WHITE):
    rrect(L, cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2, 18, fill=scr, line=INK, th=8)
    rrect(L, cx - w // 2 - 50, cy + h // 2 + 8, cx + w // 2 + 50, cy + h // 2 + 34, 10, fill=INK)
def s5(L):
    bg = WHITE
    laptop(L, 540, 560, 640, 400)
    tc = T(5, "Canva."); tl = T(5, "kostenlos,")
    tA = T(5, "Arbeitsblätter"); tP = T(5, "Präsentationen,")
    pa = ease((TA - tA + 0.1) / 0.35)
    if pa > 0:
        oy = int((1 - pa) * 40)
        rrect(L, 270, 440 + oy, 500, 700 + oy, 10, fill=fade(PAPER, WHITE, pa), line=fade(INK, WHITE, pa), th=4)
        for k in range(5): cv2.line(L, (292, 480 + oy + k * 34), (478 - (k % 2) * 40, 480 + oy + k * 34), fade(GREYL, WHITE, pa), 6, AA)
        cv2.circle(L, (440, 660 + oy), 18, fade(MINT, WHITE, pa), -1, AA)
    pp = ease((TA - tP + 0.1) / 0.35)
    if pp > 0:
        oy = int((1 - pp) * 40)
        rrect(L, 540, 470 + oy, 810, 650 + oy, 10, fill=fade(MINT, WHITE, pp), line=fade(INK, WHITE, pp), th=4)
        TXT.append((675, 520 + oy, "Thema", HEAD(40), fade(WHITE, WHITE, pp), "mm"))
        cv2.line(L, (580, 570 + oy), (770, 570 + oy), fade(WHITE, MINT, pp), 6, AA); cv2.line(L, (580, 605 + oy), (730, 605 + oy), fade(WHITE, MINT, pp), 6, AA)
    p0 = ease((TA - tl + 0.1) / 0.4)
    if p0 > 0:
        sc = 0.6 + 0.4 * p0 + 0.04 * math.sin(TA * 5)
        r = int(120 * sc)
        cv2.circle(L, (800, 330), r, GOLD, -1, AA); cv2.circle(L, (800, 330), r, INK, 6, AA)
        TXT.append((800, 310, "0 €", HEAD(int(62 * sc)), INK, "mm")); TXT.append((800, 366, "für Lehrkräfte", BODY(int(22 * sc) + 2, "SemiBold"), INK, "mm"))
    pt = ease((TA - tc + 0.1) / 0.3)
    if pt > 0: TXT.append((540, 920, "Canva", HEAD(110), fade(MINT, WHITE, pt), "mm"))
    return L
def folder(L, x, y, w, h, col, p=1.0):
    rrect(L, x, y - 22, x + w // 2, y + 10, 8, fill=fade(col, WHITE, p))
    rrect(L, x, y, x + w, y + h, 12, fill=fade(col, WHITE, p), line=fade(INK, WHITE, p), th=4)
def cloud(L, cx, cy, s, col):
    for dx, dy, r in ((-50, 10, 40), (0, -20, 55), (55, 5, 42), (10, 20, 45)): cv2.circle(L, (int(cx + dx * s), int(cy + dy * s)), int(r * s), col, -1, AA)
def s6(L):
    bg = WHITE
    tO = T(6, "Ordnern"); tR = T(6, "Rechner.")
    pc = ease((TA - tO + 0.8) / 0.5)
    if pc > 0:
        cloud(L, 540, 380, 2.0 * pc, (214, 240, 236)); cv2.circle(L, (540, 380), 1, WHITE, -1)
        TXT.append((540, 390, "Canva", HEAD(60), fade(DG, WHITE, pc), "mm"))
    for k, (x, col) in enumerate(((190, MINT), (410, (68, 130, 160)), (630, GOLD))):
        p = ease((TA - tO - 0.15 * k + 0.1) / 0.35)
        if p > 0:
            folder(L, x, 700 + int((1 - p) * 60), 190, 140, col, p)
            cv2.line(L, (x + 95, 700 + int((1 - p) * 60)), (x + 95, 560), fade(GREY, WHITE, p), 4, AA)
    tp = T(6, "Rechner.") - 1.0
    pr = ease((TA - tp) / 0.4)
    if pr > 0:
        rrect(L, 810, 640, 990, 780, 12, fill=fade(WHITE, WHITE, pr), line=fade(GREY, WHITE, pr), th=6)
        rrect(L, 870, 790, 930, 830, 6, fill=fade(GREYL, WHITE, pr)); cv2.rectangle(L, (840, 830), (960, 846), fade(GREY, WHITE, pr), -1)
        px = ease((TA - tR + 0.3) / 0.4)
        if px > 0:
            cv2.line(L, (790, 620), (790 + int(220 * px), 620 + int(240 * px)), RED, 14, AA)
            if px > 0.99: cv2.line(L, (1010, 620), (790, 860), RED, 14, AA)
    return L
def bulb(L, cx, cy, r, col=GOLD):
    cv2.circle(L, (cx, cy), r, col, -1, AA); cv2.circle(L, (cx, cy), r, INK, 5, AA)
    rrect(L, cx - r // 2, cy + r - 4, cx + r // 2, cy + r + r // 2, 6, fill=GREYL, line=INK, th=4)
def cal(L, cx, cy, w, p):
    rrect(L, cx - w // 2, cy - w // 2, cx + w // 2, cy + w // 2, 14, fill=fade(WHITE, WHITE, p), line=fade(INK, WHITE, p), th=5)
    rrect(L, cx - w // 2, cy - w // 2, cx + w // 2, cy - w // 2 + w // 4, 14, fill=fade(MINT, WHITE, p))
    for r_ in range(2):
        for c_ in range(3): cv2.circle(L, (cx - w // 4 + c_ * w // 4, cy + r_ * w // 4), 7, fade(GREY, WHITE, p), -1, AA)
def s7(L):
    bg = WHITE
    cv2.circle(L, (540, 640), 150, (232, 244, 240), -1, AA); cv2.circle(L, (540, 640), 150, INK, 6, AA)
    TXT.append((540, 640, "KI", HEAD(110), fade(DG, WHITE, ease((TA - 0.2) / 0.4)), "mm"))
    items = [(T(7, "Arbeitsblättern,"), 230, 390, "ab"), (T(7, "Brainstorming"), 850, 390, "bulb"), (T(7, "E-Mails"), 230, 930, "mail"), (T(7, "Terminen."), 850, 930, "cal")]
    for t0, x, y, kind in items:
        p = ease((TA - t0 + 0.1) / 0.35)
        if p <= 0: continue
        e = ease((TA - t0 - 0.05) / 0.5)
        cv2.line(L, (540 + int((x - 540) * 0.30), 640 + int((y - 640) * 0.30)), (540 + int((x - 540) * (0.3 + 0.45 * e)), 640 + int((y - 640) * (0.3 + 0.45 * e))), fade(MINT, WHITE, p), 6, AA)
        if kind == "ab":
            rrect(L, x - 70, y - 90, x + 70, y + 90, 10, fill=fade(PAPER, WHITE, p), line=fade(INK, WHITE, p), th=4)
            for k in range(4): cv2.line(L, (x - 48, y - 50 + k * 30), (x + 48 - (k % 2) * 25, y - 50 + k * 30), fade(GREYL, WHITE, p), 6, AA)
        elif kind == "bulb": bulb(L, x, y - 10, int(55 * p))
        elif kind == "mail": mail(L, x, y, 140, fade(WHITE, WHITE, p), fade(INK, WHITE, p), 5)
        else: cal(L, x, y, 150, p)
    return L
def s8(L):
    bg = DG
    person(L, 250, 900, 110, MINT)
    tq = T(8, "Was"); pq = ease((TA - tq - 0.1) / 0.4)
    if pq > 0:
        rrect(L, 120, 400 - int((1 - pq) * 30), 760, 680 - int((1 - pq) * 30), 44, fill=WHITE)
        cv2.fillPoly(L, [np.array([(210, 678 - int((1 - pq) * 30)), (300, 678 - int((1 - pq) * 30)), (250, 745 - int((1 - pq) * 30))], np.int32)], WHITE, AA)
        for k, (lab, col) in enumerate((("Leistungszahl", MINT), ("Canva", (68, 130, 160)), ("KI", GOLDD))):
            tt = T(8, "davon") + 0.15 * k
            q = ease((TA - tt) / 0.3)
            wch = [310, 200, 130][k]
            xx = 150 + [0, 330, 540][k]
            y = 470 + int((1 - q) * 20) if k < 3 else 470
            if k == 0: rrect(L, 150, 440, 460, 520, 30, fill=fade(col, WHITE, q), line=None); TXT.append((305, 480, lab, BODY(34, "SemiBold"), WHITE, "mm"))
            if k == 1: rrect(L, 480, 440, 660, 520, 30, fill=fade(col, WHITE, q), line=None); TXT.append((570, 480, lab, BODY(34, "SemiBold"), WHITE, "mm"))
            if k == 2: rrect(L, 330, 560, 450, 640, 30, fill=fade(col, WHITE, q), line=None); TXT.append((390, 600, lab, BODY(34, "SemiBold"), WHITE, "mm"))
        TXT.append((820, 520, "?", HEAD(130 + int(14 * math.sin(TA * 5))), GOLD, "mm"))
    p = ease((TA - T(8, "Schreib") + 0.2) / 0.5)
    if p > 0:
        oy = int((1 - p) * 40); col = fade(WHITE, bg, p)
        rrect(L, 140, 980 + oy, 940, 1110 + oy, 44, fill=None, line=col, th=6)
        for k in range(3):
            a = 0.35 + 0.65 * (math.sin(TA * 5 - k * 0.9) * 0.5 + 0.5)
            cv2.circle(L, (440 + k * 100, 1045 + oy), 20, fade(MINT, bg, a * p), -1, AA)
    return L

SCENES = {1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8}
PATH = {3: [(2.0, 1.0, 540, 675), (3.0, 1.2, 540, 720), (7.5, 1.2, 540, 720), (8.5, 1.0, 540, 675)]}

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
        pts = {1: [-0.4, 1.5, 3.5], 2: [1.0, 4.0, 7.5, 10.5], 3: [1.0, 3.0, 6.0, 9.5], 4: [1.5, 4.0, 7.0, 10.5, 13.5], 5: [1.0, 3.0, 5.0, 8.0], 6: [1.0, 2.5, 4.0, 5.2], 7: [1.0, 3.5, 6.0, 9.2], 8: [0.8, 1.5, 3.0]}
        for i, tl in pts.items():
            for t in tl: cv2.imwrite(f"stills/s{i}_{t}.png", cv2.cvtColor(frame(i, t), cv2.COLOR_RGB2BGR))
    else:
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS),
            "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "stumm.mp4"], stdin=subprocess.PIPE)
        for i in range(1, NS + 1):
            for f in range(int(FPS * DUR[i - 1])):
                proc.stdin.write(frame(i, (f / FPS - A0) * K).tobytes())
        proc.stdin.close(); proc.wait(); print("fertig", sum(DUR))
