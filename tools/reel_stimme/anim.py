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
def s1(L):
    bg = DG
    headline(bg, WHITE, ["Das kann im", "Referendariat ein", "echter Zeitfresser sein."], 190, 70, [0.0, 0.7, 1.7], lh=92)
    p = ease((TA + 0.3) / 0.6)
    rrect(L, 190, 700 + int((1 - p) * 40), 600, 1090 + int((1 - p) * 40), 16, fill=(30, 92, 76), line=WHITE, th=5)
    for k in range(5): cv2.line(L, (230, 780 + k * 50 + int((1 - p) * 40)), (560 - (k % 2) * 80, 780 + k * 50 + int((1 - p) * 40)), (90, 150, 135), 6, AA)
    fast = TA * 220
    col = WHITE if TA < 2.4 else fade(RED, DG, ease((TA - 2.4) / 0.4)) if False else WHITE
    clock(L, 800, 880, 120, -90 + fast, -60 + fast / 12, WHITE if TA < 2.4 else (240, 120, 105), 9)
    return L
def keycap(L, cx, cy, d, press):
    oy = int(8 * press)
    rrect(L, cx - 60, cy - 50 + oy + (8 - 8 * press if False else 0), cx + 60, cy + 50 + oy, 16, fill=fade(MINT, PAPER, press * 0.8) if press > 0.05 else PAPER, line=INK, th=5)
    dx, dy = {"l": (-1, 0), "u": (0, -1), "r": (1, 0), "d": (0, 1)}[d]
    col = WHITE if press > 0.5 else INK
    cv2.arrowedLine(L, (cx - dx * 24, cy + oy - dy * 24), (cx + dx * 24, cy + oy + dy * 24), col, 8, AA, tipLength=0.5)
def pulse(t0, dur=0.25):
    return ease((TA - t0) / 0.08) * (1 - ease((TA - t0 - dur) / 0.1))
def s2(L):
    bg = WHITE
    headline(bg, INK, ["Noch ein kleines", "bisschen..."], 190, 70, [0.0, 0.5], lh=88)
    rrect(L, 110, 470, 970, 930, 22, fill=(60, 66, 70), line=INK, th=5)
    rrect(L, 140, 500, 940, 900, 10, fill=WHITE)
    cv2.rectangle(L, (500, 930), (580, 980), (60, 66, 70), -1, AA); cv2.rectangle(L, (400, 975), (680, 995), (60, 66, 70), -1, AA)
    steps = lambda t0, n: sum(ease((TA - t0 - 0.28 * k) / 0.12) for k in range(n))
    ax = -int(9 * steps(2.5, 3)) + 27
    by = -int(8 * steps(5.5, 3)) + 24
    cd = max(TA - 7.9, 0.0)
    cx = int(14 * math.sin(cd * 18) * math.exp(-cd * 1.2)) if TA > 7.9 else 0
    cy = int(10 * math.sin(cd * 13 + 1) * math.exp(-cd * 1.2)) if TA > 7.9 else 0
    fbox(L, 190 + ax, 560, 420, 70, "head")
    fbox(L, 190, 670 + by, 300, 200, "pic")
    fbox(L, 560 + cx, 670 + cy, 320, 200, "table")
    cv2.line(L, (190, 520), (190, 890), (200, 200, 200), 3, AA)
    mx = 640 - int(120 * ease((TA - 2.4) / 0.9)) + int(80 * ease((TA - 5.4) / 0.9)) - int(0 * TA)
    my = 600 + int(20 * math.sin(TA * 1.5))
    cv2.fillPoly(L, [np.array([(mx, my), (mx, my + 52), (mx + 15, my + 40), (mx + 38, my + 40)], np.int32)], INK, AA)
    keycap(L, 330, 1110, "l", pulse(2.5) + pulse(2.78) + pulse(3.06))
    keycap(L, 540, 1110, "u", pulse(5.5) + pulse(5.78) + pulse(6.06))
    kd = pulse(7.9, 0.2) + pulse(8.2, 0.2)
    keycap(L, 750, 1110, "r", min(kd, 1))
    return L
def s3(L):
    bg = WHITE
    headline(bg, INK, ["Kommt dir das", "bekannt vor?"], 190, 70, [0.0, 0.5], lh=88)
    person(L, 290, 1000, 110, MINT)
    p = ease((TA - 0.9) / 0.4)
    if p > 0:
        bubble(L, 120, 520, 460, 720, 270, PAPER, INK, p)
        TXT.append((290, 620 - int(6 * math.sin(TA * 3)), "?", HEAD(120), fade(MINT, PAPER, p), "mm"))
    rrect(L, 560, 480, 960, 1100, 150, fill=(222, 238, 244), line=INK, th=6)
    for k in range(3): cv2.line(L, (600 + k * 70, 560 + k * 20), (700 + k * 70, 500 + k * 20), (250, 252, 253), 10, AA)
    pm = ease((TA - 0.2) / 0.5)
    person(L, 760, 1040, int(90 * pm), fade(MINT, (222, 238, 244), 0.7))
    fb = ease((TA - 0.5) / 0.4)
    if fb > 0:
        sw = int(18 * math.sin(TA * 4))
        fbox(L, 690 + sw, 780, 140, 90, "table", GREY)
    pe = ease((TA - 1.36) / 0.4)
    if pe > 0: heart(L, 420, 840, int(80 * pe))
    return L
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
def s4(L):
    bg = WHITE
    d = ease((TA - 0.05) / 0.35)
    by = int(-260 + 330 * d) if TA < 0.4 else int(70 + 14 * math.exp(-(TA - 0.4) * 5) * math.sin((TA - 0.4) * 22))
    rrect(L, 70, 170 + by - 70, 1010, 330 + by - 70, 26, fill=DG)
    TXT.append((540, 250 + by - 70, "Perfektionismus", HEAD(92), WHITE, "mm"))
    pa = ease((TA - 1.0) / 0.4)
    TXT.append((540, 440, "bei Arbeitsblättern und PowerPoints", BODY(40, "SemiBold"), fade(INK, WHITE, pa), "mm"))
    if pa > 0:
        hourglass(L, 280, 820, 380, 110, min(max((TA - 1.0) / 3.8, 0.0), 1.0))
        bx, byy = 560, 660
        fbox(L, bx, byy, 340, 220, "pic")
        cv2.arrowedLine(L, (bx, byy + 260), (bx + 340, byy + 260), RED, 6, AA, tipLength=0.04)
        cv2.arrowedLine(L, (bx + 340, byy + 260), (bx, byy + 260), RED, 6, AA, tipLength=0.04)
        for k in range(0, 340, 20): cv2.line(L, (bx + k, byy + 290), (bx + k, byy + 290 + (22 if k % 100 == 0 else 12)), GREY, 3, AA)
        cv2.line(L, (bx, byy + 290), (bx + 340, byy + 290), GREY, 3, AA)
        TXT.append((bx + 170, byy + 340, "genau 3,2 mm?", BODY(34, "SemiBold"), fade(RED, WHITE, ease((TA - 2.0) / 0.4)), "mm"))
    return L
def magnifier(L, cx, cy, r, p):
    cv2.circle(L, (cx, cy), r, WHITE, -1, AA)
    cv2.circle(L, (cx, cy), r, INK, 8, AA)
    cv2.line(L, (cx + int(r * 0.7), cy + int(r * 0.7)), (cx + int(r * 1.5), cy + int(r * 1.5)), INK, 18, AA)
def s5(L):
    bg = WHITE
    headline(bg, INK, ["Der Millimeter", "ist egal"], 190, 70, [0.0, 0.5], lh=88)
    cv2.rectangle(L, (150, 480), (500, 600), (240, 245, 244), -1, AA); cv2.rectangle(L, (150, 480), (500, 600), INK, 4, AA)
    cv2.rectangle(L, (514, 480), (900, 600), (240, 245, 244), -1, AA); cv2.rectangle(L, (514, 480), (900, 600), INK, 4, AA)
    pm = ease((TA - 0.8) / 0.5)
    if pm > 0:
        cx, cy, r = 507, 610 + int((1 - pm) * 30), 190
        cv2.circle(L, (cx, cy), r, WHITE, -1, AA)
        cv2.rectangle(L, (cx - 150, cy - 90), (cx - 30, cy + 90), (240, 245, 244), -1, AA); cv2.rectangle(L, (cx - 150, cy - 90), (cx - 30, cy + 90), INK, 5, AA)
        cv2.rectangle(L, (cx + 30, cy - 90), (cx + 150, cy + 90), (240, 245, 244), -1, AA); cv2.rectangle(L, (cx + 30, cy - 90), (cx + 150, cy + 90), INK, 5, AA)
        cv2.arrowedLine(L, (cx - 28, cy), (cx + 28, cy), RED, 5, AA, tipLength=0.3); cv2.arrowedLine(L, (cx + 28, cy), (cx - 28, cy), RED, 5, AA, tipLength=0.3)
        TXT.append((cx, cy + 135, "1 mm", BODY(34, "SemiBold"), RED, "mm"))
        cv2.circle(L, (cx, cy), r, INK, 8, AA)
        cv2.line(L, (cx + 134, cy + 134), (cx + 220, cy + 220), INK, 18, AA)
    px = ease((TA - 2.2) / 0.3)
    if px > 0:
        cx, cy = 507, 610
        cv2.line(L, (cx - 170, cy - 170), (cx - 170 + int(340 * px), cy - 170 + int(340 * px)), (232, 90, 80), 14, AA)
        if px > 0.99: cv2.line(L, (cx + 170, cy - 170), (cx - 170, cy + 170), (232, 90, 80), 14, AA)
    for cx, col, lab, t0, ts in [(280, DG, "Prüfer", 0.6, 2.3), (800, MINT, "Schüler", 3.0, 3.5)]:
        pp = ease((TA - t0) / 0.4)
        if pp > 0:
            sh = int(10 * math.sin(max(TA - ts, 0) * 8) * math.exp(-max(TA - ts, 0) * 2)) if TA > ts else 0
            person(L, cx, 1050 + sh, 90, col)
            TXT.append((cx, 1180, lab, BODY(30, "SemiBold"), GREY, "mm"))
            ps = ease((TA - ts) / 0.4)
            if ps > 0: heart(L, cx, 920, int(70 * ps))
    return L
def s6(L):
    bg = WHITE
    headline(bg, INK, ["Aufbau und", "Inhalte zählen"], 190, 70, [0.0, 0.5], lh=88)
    t0 = T(6, "strukturelle")
    cols = [DG, MINT, DG, MINT]
    for k in range(4):
        p = (TA - t0 - 0.3 * k) / 0.35
        if p <= 0: continue
        dy = int((1 - ease(p)) * -300)
        y = 960 - k * 120 + dy
        rrect(L, 130, y, 530, y + 105, 14, fill=cols[k])
        cv2.line(L, (170, y + 52), (400, y + 52), WHITE, 6, AA)
    TXT.append((330, 1140, "Aufbau", BODY(34, "SemiBold"), GREY, "mm"))
    ti = T(6, "Inhalte")
    pi = ease((TA - ti + 0.3) / 0.4)
    if pi > 0:
        rrect(L, 610, 540 + int((1 - pi) * 40), 940, 1060 + int((1 - pi) * 40), 18, fill=PAPER, line=INK, th=5)
        for k in range(7):
            pk = ease((TA - ti - 0.15 * k) / 0.3)
            if pk > 0: cv2.line(L, (650, 600 + k * 64), (650 + int((250 - (k % 3) * 50) * pk), 600 + k * 64), MINT if k % 3 == 0 else GREYL, 8, AA)
        TXT.append((775, 1140, "Inhalt", BODY(34, "SemiBold"), GREY, "mm"))
        check(L, 880, 1020, 40, MINT, 12, ease((TA - ti - 1.0) / 0.4))
    return L
def balloon(L, cx, cy, rx, ry, col, lab, size, hand):
    cv2.line(L, (cx, cy + ry), hand, GREY, 3, AA)
    cv2.ellipse(L, (cx, cy), (rx, ry), 0, 0, 360, col, -1, AA)
    cv2.fillPoly(L, [np.array([(cx - 10, cy + ry + 10), (cx + 10, cy + ry + 10), (cx, cy + ry - 4)], np.int32)], col, AA)
    cv2.ellipse(L, (cx - rx // 3, cy - ry // 3), (rx // 6, ry // 4), -30, 0, 360, tuple(min(255, c + 70) for c in col), -1, AA)
    TXT.append((cx, cy + 6, lab, BODY(size, "SemiBold"), WHITE, "mm"))
def s7(L):
    bg = WHITE
    headline(bg, INK, ["Nicht in Details", "verlieren"], 190, 70, [0.0, 0.5], lh=88)
    hand = (360, 1000)
    person(L, 330, 1090, 100, DG)
    t0 = T(7, "Planungsdetails")
    f = min(max((TA - t0) / 2.4, 0.0), 1.0) ** 1.7
    for k, (bx, by, col, lab, sz) in enumerate([(220, 700, (232, 90, 80), "mm", 44), (350, 640, GOLD, "bündig", 30), (470, 720, PARENT, "Schrift", 32)]):
        wob = int(8 * math.sin(TA * 2 + k))
        if f <= 0.0:
            x, y = bx + wob, by
            balloon(L, x, y, 66, 82, col, lab, sz, (hand[0] + (k - 1) * 8, hand[1]))
        else:
            x = bx + int(f * (760 + 90 * k)); y = by - int(f * (520 + 60 * k)) + int(10 * math.sin(TA * 3 + k) * f)
            if x < 1220 and y > -150:
                bot = (x, y + 82)
                end = (x - int(40 * f) - 10 + int(14 * math.sin(TA * 5 + k)), y + 82 + 150)
                mid = (x - int(30 * f), y + 82 + 80)
                pts = np.array([bot, mid, end], np.int32)
                cv2.polylines(L, [pts], False, GREY, 3, AA)
                balloon(L, x, y, 66, 82, col, lab, sz, bot)
    pb = ease((TA - 0.3) / 0.5)
    if pb > 0:
        by = 800 + int(8 * math.sin(TA * 1.6)) + int((1 - pb) * 80)
        cv2.line(L, (700, by + 140), (380, hand[1]), GREY, 3, AA)
        cv2.ellipse(L, (700, by), (115, 140), 0, 0, 360, MINT, -1, AA)
        cv2.ellipse(L, (655, by - 50), (20, 38), -30, 0, 360, (130, 220, 212), -1, AA)
        TXT.append((700, by + 6, "Inhalt", BODY(44, "SemiBold"), WHITE, "mm"))
    pc = ease((TA - T(7, "ausschlaggebend")) / 0.4)
    if pc > 0: check(L, 880, 700, 46, MINT, 14, pc)
    return L
def s8(L):
    bg = DG
    headline(bg, WHITE, ["Wo investierst du", "zu viel Zeit?"], 190, 76, [0.0, 0.7], lh=96)
    p = ease((TA - 2.2) / 0.5)
    if p > 0:
        oy = int((1 - p) * 40); col = fade(WHITE, bg, p)
        rrect(L, 160, 700 + oy, 920, 960 + oy, 44, fill=None, line=col, th=6)
        cv2.fillPoly(L, [np.array([(250, 958 + oy), (330, 958 + oy), (230, 1030 + oy)], np.int32)], bg, AA)
        cv2.polylines(L, [np.array([(250, 960 + oy), (230, 1030 + oy), (330, 960 + oy)], np.int32)], False, col, 6, AA)
        for k in range(3):
            a = 0.35 + 0.65 * (math.sin(TA * 5 - k * 0.9) * 0.5 + 0.5)
            cv2.circle(L, (440 + k * 100, 830 + oy), 20, fade(MINT, bg, a * p), -1, AA)
    return L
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
SCENES = {1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8}
PATH = {2: [(0.3, 1.0, 540, 675), (1.2, 1.3, 540, 830), (8.6, 1.3, 540, 830), (9.6, 1.0, 540, 675)]}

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
        pts = {1: [0.0, 1.5, 3.0], 2: [0.5, 3.0, 6.0, 8.5], 3: [0.5, 1.5], 4: [0.1, 1.2, 2.4, 3.6, 4.8], 5: [1.5, 2.6, 3.8], 6: [1.0, 2.5, 3.8], 7: [1.7, 2.1, 2.5, 2.9, 3.4], 8: [3.0]}
        for i, tl in pts.items():
            for t in tl: cv2.imwrite(f"stills/s{i}_{t}.png", cv2.cvtColor(frame(i, t), cv2.COLOR_RGB2BGR))
    else:
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS),
            "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "stumm.mp4"], stdin=subprocess.PIPE)
        for i in range(1, NS + 1):
            for f in range(int(FPS * DUR[i - 1])):
                proc.stdin.write(frame(i, (f / FPS - A0) * K).tobytes())
        proc.stdin.close(); proc.wait(); print("fertig", sum(DUR))
