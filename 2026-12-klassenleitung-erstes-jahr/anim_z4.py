import sys, math, cv2, numpy as np, subprocess, os
sys.path.insert(0, "/home/claude/mrmint-posts/tools"); sys.path.insert(0, "/home/claude/test-holz/z4")
from mrmint_mint2 import BODY, HEAD
from PIL import Image, ImageDraw
from words_z4 import chunks
W, H = 1080, 1350; FPS = 30
DG = (16, 72, 57); WHITE = (255, 255, 255); MINT = (44, 168, 158); INK = (18, 26, 24)
GREY = (150, 160, 157); GREYL = (226, 231, 229); RED = (200, 70, 60); PAPER = (246, 248, 247)
AA = cv2.LINE_AA
AUD = [3.709, 6.922, 6.922, 9.169, 9.639, 10.371, 6.348, 3.971]
A0 = 0.4; TAIL = 0.9; K = 1.08
DUR = [A0 + a / K + TAIL for a in AUD]
SLIDE_Y = 170; CAPY = 1345; SH = 1090
dark = {1, 8}
SUBS = {i: chunks(i) for i in range(1, 9)}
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
def s1(L):
    bg = DG
    headline(bg, WHITE, ["Deine erste", "Klassenleitung?", "Mach dir nicht zu viel", "Stress."], 190, 70, [-5, -5, -5, -5], lh=88)
    p = ease((TA + 0.5) / 1.8); cv2.rectangle(L, (80, 560), (80 + 76 + int(300 * p), 566), MINT, -1, AA)
    for k, (x, y, a) in enumerate([(120, 760, -8), (330, 700, 5), (560, 770, -4), (770, 710, 7)]):
        oy = int(10 * math.sin(TA * 2.2 + k * 1.3)); ox = int(4 * math.sin(TA * 1.7 + k))
        note(L, x + ox, y + oy, 190, 190, 3, col=WHITE, bg=(30, 92, 76))
    cv2.circle(L, (540, 1050), 0, WHITE, -1)
    return L
def s2(L):
    bg = WHITE
    headline(bg, INK, ["Viele neue", "To-dos"], 190, 66, [0.0, 0.4], lh=82)
    rows = [("Elternabend", 1.0), ("Einsammeln", 1.5), ("Austeilen", 2.0), ("Gespräche", 2.5)]
    for k, (lab, t0) in enumerate(rows):
        p = ease((TA - t0) / 0.35)
        if p <= 0: continue
        y = 470 + k * 120; ox = int((1 - p) * 60)
        rrect(L, 80 + ox, y - 40, 480 + ox, y + 40, 16, fill=PAPER, line=INK, th=4)
        rrect(L, 104 + ox, y - 18, 140 + ox, y + 18, 6, fill=WHITE, line=INK, th=4)
        TXT.append((168 + ox, y, lab, BODY(34, "SemiBold"), fade(INK, PAPER, p), "lm"))
    pc = ease((TA - 3.0) / 0.5)
    if pc > 0:
        ang = TA * 120 if TA > 3.6 else 0
        clock(L, 820, 560, int(120 * pc), -90 + (TA - 3.0) * 240, -60, fade(INK, WHITE, pc), 7)
        if 3.8 < TA < 5.0:
            for sgn in (-1, 1): cv2.line(L, (820 + sgn * 150, 450), (820 + sgn * 175, 420 + int(6 * math.sin(TA * 30))), RED, 6, AA)
    ps = ease((TA - 5.2) / 1.6)
    if ps > 0:
        x0, y0, w, h = 700, 780, 90, 300
        shake = int(4 * math.sin(TA * 40)) if TA > 6.0 else 0
        cv2.rectangle(L, (x0 + shake, y0), (x0 + w + shake, y0 + h), INK, 5, AA)
        fh = int((h - 12) * ps); cv2.rectangle(L, (x0 + 8 + shake, y0 + h - 6 - fh), (x0 + w - 8 + shake, y0 + h - 6), RED, -1, AA)
        cv2.circle(L, (x0 + w // 2 + shake, y0 + h + 40), 50, RED, -1, AA)
    return L
def calendar(L, x0, y0, w, h, mark=0.0, ok=0.0):
    rrect(L, x0, y0, x0 + w, y0 + h, 18, fill=WHITE, line=INK, th=5)
    cv2.rectangle(L, (x0, y0), (x0 + w, y0 + 60), DG, -1, AA)
    for r in range(3):
        for c in range(5):
            cx = x0 + 50 + c * (w - 100) // 4; cy = y0 + 120 + r * 80
            cv2.circle(L, (cx, cy), 10, GREYL, -1, AA)
    cx, cy = x0 + 50 + 3 * (w - 100) // 4, y0 + 200
    if mark > 0: cv2.circle(L, (cx, cy), int(30 * mark), RED if ok < 0.5 else MINT, 6, AA)
def s3(L):
    bg = WHITE
    headline(bg, INK, ["Alles aufschreiben,", "Fristen locker sehen"], 190, 62, [0.0, 0.4], lh=78)
    pn = ease((TA - 0.3) / 0.4)
    if pn > 0:
        rrect(L, 80, 450, 440, 850, 18, fill=PAPER, line=INK, th=4)
        for k in range(4):
            q = ease((TA - 0.6 - k * 0.2) / 0.3)
            y = 530 + k * 80
            if q > 0:
                cv2.line(L, (190, y), (190 + int(200 * q), y), GREYL, 8, AA)
                rrect(L, 110, y - 16, 142, y + 16, 6, fill=WHITE, line=INK, th=3)
                if k < 3 or TA > 1.4: check(L, 126, y, 22, MINT, 6, ease((TA - 1.0 - k * 0.15) / 0.3))
    pc = ease((TA - 2.0) / 0.4)
    if pc > 0:
        mk = ease((TA - 3.1) / 0.3); ok = 1 if TA > 4.0 else 0
        calendar(L, 560, 450, 420, 330, mk, ok)
        if ok: check(L, 560 + 50 + 3 * 80 + 10, 650, 40, MINT, 8, ease((TA - 4.0) / 0.4))
    pk = ease((TA - 5.2) / 0.5)
    if pk > 0:
        person(L, 270, 1030, 70, DG)
        bubble(L, 380, 880, 960, 1030, 450, PAPER, INK)
        TXT.append((670, 950, "Denk an die Frist", HEAD(38), fade(MINT, PAPER, pk), "mm"))
    return L
def s4(L):
    bg = WHITE
    headline(bg, INK, ["Deine Linie", "muss spürbar sein"], 190, 66, [0.0, 0.4], lh=82)
    for k, (lab, t0) in enumerate([("authentisch", 1.72), ("dran bleiben", 2.64), ("fair", 3.72)]):
        p = ease((TA - t0) / 0.35)
        if p <= 0: continue
        y = 470 + k * 110
        check(L, 110, y, 40, MINT, 9, p)
        TXT.append((170 + int((1 - p) * 40), y, lab, HEAD(54), fade(INK, WHITE, p), "lm"))
    pr = ease((TA - 5.0) / 0.5)
    if pr > 0:
        y0 = 860
        for (x0, lab, col) in [(100, "Regel", DG), (640, "Folge", MINT)]:
            rrect(L, x0, y0, x0 + 340, y0 + 150, 26, fill=col)
            TXT.append((x0 + 170, y0 + 75, lab, HEAD(46), WHITE, "mm"))
        ar = ease((TA - 7.0) / 0.9)
        cv2.arrowedLine(L, (450, y0 + 75), (int(lerp(450, 630, ar)), y0 + 75), INK, 10, AA, tipLength=0.25)
        if TA > 7.9:
            for (x, lab) in [(540, "wann")]:
                TXT.append((540, y0 - 40, "wann + was", BODY(30, "SemiBold"), fade(MINT, WHITE, ease((TA - 7.9) / 0.4)), "mm"))
    return L
def s5(L):
    bg = WHITE
    headline(bg, INK, ["Zu Beginn", "etwas strenger"], 190, 66, [0.0, 0.4], lh=82)
    x0, x1, y = 120, 960, 560
    cv2.line(L, (x0, y), (x1, y), GREYL, 16, AA)
    kn = ease((TA - 1.0) / 1.2); kx = int(lerp(x0 + 100, x1 - 100, kn))
    cv2.line(L, (x0, y), (kx, y), DG, 16, AA)
    cv2.circle(L, (kx, y), 40, MINT, -1, AA); cv2.circle(L, (kx, y), 40, INK, 4, AA)
    TXT.append((x0, y + 70, "locker", BODY(30, "SemiBold"), GREY, "lm")); TXT.append((x1, y + 70, "streng", BODY(30, "SemiBold"), MINT, "rm"))
    ps = ease((TA - 5.6) / 0.4); pl = ease((TA - 6.7) / 0.4)
    if ps > 0:
        rrect(L, 100, 720, 480, 900, 22, fill=PAPER, line=RED, th=5)
        TXT.append((290, 780, "Sanktion", HEAD(40), fade(RED, PAPER, ps), "mm")); cv2.line(L, (160, 840), (420, 840), GREYL, 8, AA)
    if pl > 0:
        rrect(L, 600, 720, 980, 900, 22, fill=PAPER, line=MINT, th=5)
        TXT.append((790, 780, "Lob", HEAD(40), fade(MINT, PAPER, pl), "mm")); cv2.line(L, (660, 840), (920, 840), GREYL, 8, AA)
    L2 = stamp(L, "NICHT ZU VIEL", 540, 1010, -5, DG, ease((TA - 8.6) / 0.4))
    L[:] = L2
    return L
def s6(L):
    bg = WHITE
    headline(bg, INK, ["Ein Modell,", "das zu dir passt"], 190, 66, [0.0, 0.4], lh=82)
    sel = ease((TA - 1.9) / 0.5)
    for k in range(5):
        p = ease((TA - 0.8 - k * 0.12) / 0.3)
        if p <= 0: continue
        x = 90 + k * 190; y = 460 - (int(40 * sel) if k == 2 else 0)
        hot = (k == 2)
        rrect(L, x, y, x + 160, y + 220, 18, fill=(205, 238, 233) if hot and sel > 0.5 else PAPER, line=MINT if hot and sel > 0.5 else INK, th=5)
        for j in range(3 if hot else 5): cv2.line(L, (x + 24, y + 50 + j * 36), (x + 136, y + 50 + j * 36), MINT if hot and sel > 0.5 else GREYL, 6, AA)
        if hot and sel > 0.8: check(L, x + 80, y + 250, 36, MINT, 8, ease((TA - 2.7) / 0.4))
    # Monate
    pm = ease((TA - 4.2) / 0.4)
    if pm > 0:
        TXT.append((90, 830, "Monate", BODY(28, "SemiBold"), GREY, "lm"))
        for k in range(12):
            x = 90 + k * 75; y = 880
            if k < 3: c = MINT if TA > 4.6 + k * 0.3 else GREYL
            else:
                c = GREYL
            if TA > 7.9 + k * 0.17 and TA > 7.9: c = MINT
            cv2.rectangle(L, (x, y), (x + 62, y + 62), c, -1, AA)
        if 5.5 < TA < 7.9:
            q = ease((TA - 5.5) / 0.3)
            cx, cy = 90 + 3 * 75 + 120, 911
            cv2.line(L, (cx - int(34 * q), 911 - int(34 * q)), (cx + int(34 * q), 911 + int(34 * q)), RED, 10, AA)
            cv2.line(L, (cx + int(34 * q), 911 - int(34 * q)), (cx - int(34 * q), 911 + int(34 * q)), RED, 10, AA)
        if TA > 9.8:
            TXT.append((540, 1030, "das ganze Jahr", BODY(34, "SemiBold"), fade(MINT, WHITE, ease((TA - 9.8) / 0.4)), "mm"))
    return L
def s7(L):
    bg = WHITE
    headline(bg, INK, ["Im zweiten Jahr", "lockerer"], 190, 66, [0.0, 0.4], lh=82)
    person(L, 200, 780 + int(5 * math.sin(TA * 2)), 100, DG)
    cv2.ellipse(L, (200, 740), (26, 14), 0, 0, 180, WHITE, 6, AA)
    pb = ease((TA - 2.4) / 0.4)
    if pb > 0:
        bubble(L, 340, 520, 700, 650, 380, PAPER, INK)
        for k in range(2): cv2.line(L, (380, 570 + k * 44), (660 - k * 80, 570 + k * 44), MINT, 8, AA)
    dots = [(560 + (k % 4) * 110, 800 + (k // 4) * 110) for k in range(8)]
    for k, (x, y) in enumerate(dots):
        p = ease((TA - 1.0 - k * 0.08) / 0.3)
        if p > 0: cv2.circle(L, (x, y + int(6 * math.sin(TA * 3 + k)) if TA > 3.9 else y), int(30 * p), MINT, -1, AA)
    pw = ease((TA - 5.0) / 0.4)
    if pw > 0:
        pts = np.array([(840, 520), (780, 640), (900, 640)], np.int32)
        cv2.fillPoly(L, [pts], fade(RED, WHITE, pw), AA); TXT.append((840, 612, "!", HEAD(54), WHITE, "mm"))
    return L
def s8(L):
    bg = DG
    headline(bg, WHITE, ["Wie war dein erstes", "Jahr als", "Klassenlehrer?"], 190, 74, [0.0, 0.7, 1.4], lh=90)
    p = ease((TA - 2.6) / 0.5)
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
SCENES = {1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8}
PATH = {2: [(0.35, 1.0, 540, 675), (1.25, 2.4, 280, 470), (1.65, 2.4, 280, 470), (2.0, 2.4, 280, 590), (2.5, 2.4, 280, 710), (3.0, 2.4, 280, 830), (3.4, 2.4, 280, 830), (4.4, 1.0, 540, 675)]}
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
        pts = {1: [0.0, 1.5], 2: [0.6, 0.95, 1.2, 2.2, 3.0, 3.8, 5.0], 3: [1.5, 4.5, 6.5], 4: [3.0, 8.5], 5: [2.5, 6.0, 9.5], 6: [2.8, 6.5, 10.5], 7: [1.5, 5.5], 8: [3.5]}
        for i, tl in pts.items():
            for t in tl: cv2.imwrite(f"stills/s{i}_{t}.png", cv2.cvtColor(frame(i, t), cv2.COLOR_RGB2BGR))
    else:
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS),
            "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "stumm.mp4"], stdin=subprocess.PIPE)
        for i in range(1, 9):
            for f in range(int(FPS * DUR[i - 1])):
                proc.stdin.write(frame(i, (f / FPS - A0) * K).tobytes())
        proc.stdin.close(); proc.wait(); print("fertig", sum(DUR))
