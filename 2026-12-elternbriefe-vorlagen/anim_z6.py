import sys, math, cv2, numpy as np, subprocess, os
sys.path.insert(0, "/home/claude/mrmint-posts/tools"); sys.path.insert(0, "/home/claude/test-holz/z6")
from mrmint_mint2 import BODY, HEAD
from PIL import Image, ImageDraw
from words_z6 import chunks
W, H = 1080, 1350; FPS = 30
DG = (16, 72, 57); WHITE = (255, 255, 255); MINT = (44, 168, 158); INK = (18, 26, 24)
GREY = (150, 160, 157); GREYL = (226, 231, 229); RED = (200, 70, 60); PAPER = (246, 248, 247)
AA = cv2.LINE_AA
AUD = [5.747, 6.269, 4.571, 10.71, 10.789, 6.034, 6.557, 3.527]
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
def s1(L):
    bg = DG
    headline(bg, WHITE, ["Aufgaben außerhalb", "des Unterrichts?", "So sparst du Zeit."], 190, 74, [-5, -5, -5], lh=94)
    p = ease((TA + 0.5) / 1.8); cv2.rectangle(L, (80, 640), (80 + 76 + int(300 * p), 646), MINT, -1, AA)
    for k, (x, y, a) in enumerate([(90, 800, 0), (300, 760, 0), (510, 810, 0)]):
        oy = int(10 * math.sin(TA * 2.2 + k * 1.3)); ox = int(4 * math.sin(TA * 1.7 + k))
        note(L, x + ox, y + oy, 190, 190, 3, col=WHITE, bg=(30, 92, 76))
    clock(L, 860, 900 + int(4 * math.sin(TA * 2)), 110, -90 + TA * 90, -60 + TA * 7, WHITE, 7)
    pk = ease((TA - 4.0) / 0.5)
    if pk > 0: check(L, 860, 900, 100, MINT, 16, min(pk * 1.3, 1))
    return L
def s2(L):
    bg = WHITE
    headline(bg, INK, ["Einmal", "vorformulieren"], 190, 70, [0.0, 0.4], lh=88)
    pa = ease((TA - 1.2) / 0.4)
    if pa > 0:
        ox = int((1 - pa) * 60)
        sheet(L, 70 - ox, 470, 400, 480, 6)
        rrect(L, 94 - ox, 560, 340 - ox, 612, 10, fill=(214, 240, 236), line=MINT, th=4)
    for k, (nm, t0, t1) in enumerate([("Mia", 5.2, 4.5), ("Ben", 5.7, 4.75), ("Lea", 6.2, 5.0)]):
        pk = ease((TA - t1 + 0.2) / 0.4)
        if pk <= 0: continue
        y = 470 + k * 165; ox = int((1 - pk) * 60)
        sheet(L, 580 + ox, y, 400, 140, 1)
        cv2.arrowedLine(L, (480, 700), (570, y + 70), MINT, 6, AA, tipLength=0.25) if pk > 0.9 else None
        rrect(L, 604 + ox, y + 64, 800 + ox, y + 112, 8, fill=(214, 240, 236), line=MINT, th=3)
        if TA > t0: TXT.append((702 + ox, y + 88, nm, BODY(30, "SemiBold"), INK, "mm"))
    return L
def s3(L):
    bg = WHITE
    headline(bg, INK, ["Vorlagen", "in iServ"], 190, 70, [0.0, 0.4], lh=88)
    pa = ease((TA - 0.3) / 0.4)
    rrect(L, 80, 500, 1000, 1080, 24, fill=PAPER, line=INK, th=5)
    cv2.rectangle(L, (82, 502), (998, 560), DG, -1, AA)
    for k, c in enumerate([RED, GOLD, MINT]): cv2.circle(L, (120 + k * 40, 531), 11, c, -1, AA)
    cv2.line(L, (330, 560), (330, 1078), GREYL, 4, AA)
    names = ["Start", "Aufgaben", "Elternbriefe", "Kalender"]
    hl = ease((TA - 3.4) / 0.4)
    for k, nm in enumerate(names):
        y = 640 + k * 100
        if nm == "Elternbriefe" and hl > 0: rrect(L, 100, y - 36, 312, y + 36, 14, fill=fade(MINT, PAPER, hl))
        TXT.append((120, y, nm, BODY(30, "SemiBold"), WHITE if (nm == "Elternbriefe" and hl > 0.6) else GREY, "lm"))
    for k in range(3):
        pc = ease((TA - 2.2 - k * 0.35) / 0.4)
        if pc > 0:
            sheet(L, 370 + int((1 - pc) * 50), 600 + k * 150, 590, 120, 1)
            cv2.rectangle(L, (386 + int((1 - pc) * 50), 628 + k * 150), (404 + int((1 - pc) * 50), 646 + k * 150), MINT, -1, AA)
    return L
def s4(L):
    bg = WHITE
    headline(bg, INK, ["Rückmeldung", "einstellen"], 190, 70, [0.0, 0.4], lh=88)
    pa = ease((TA - 2.0) / 0.4)
    if pa > 0:
        oy = int((1 - pa) * 50)
        rrect(L, 70, 470 + oy, 510, 830 + oy, 24, fill=PAPER, line=INK, th=5)
        cv2.circle(L, (290, 600 + oy), 70, fade(MINT, PAPER, pa), -1, AA)
        check(L, 290, 600 + oy, 70, WHITE, 14, ease((TA - 3.5) / 0.5))
        TXT.append((290, 740 + oy, "gelesen", BODY(36, "SemiBold"), INK, "mm"))
    pb = ease((TA - 4.9) / 0.4)
    if pb > 0:
        oy = int((1 - pb) * 50)
        rrect(L, 570, 470 + oy, 1010, 830 + oy, 24, fill=PAPER, line=INK, th=5)
        rrect(L, 610, 530 + oy, 970, 620 + oy, 20, fill=MINT)
        TXT.append((790, 575 + oy, "Bestätigen", BODY(36, "SemiBold"), WHITE, "mm"))
        pr = ease((TA - 6.8) / 0.4)
        rrect(L, 610, 680 + oy, 970, 770 + oy, 20, fill=WHITE, line=fade(RED, WHITE, max(pr, 0.25)), th=5)
        TXT.append((790, 725 + oy, "Ablehnen", BODY(36, "SemiBold"), fade(RED, WHITE, max(pr, 0.25)), "mm"))
    for lab, t0, x0 in [("Elternabend", 9.0, 70), ("Elterngespräch", 10.2, 520)]:
        p = ease((TA - t0) / 0.4)
        if p > 0:
            oy = int((1 - p) * 40); wd = 440 if lab == "Elterngespräch" else 400
            rrect(L, x0, 930 + oy, x0 + wd, 1030 + oy, 50, fill=DG)
            TXT.append((x0 + wd // 2, 980 + oy, lab, BODY(34, "SemiBold"), WHITE, "mm"))
    return L
def s5(L):
    bg = WHITE
    headline(bg, INK, ["Rückmeldung", "zum Kind"], 190, 70, [0.0, 0.4], lh=88)
    for k, (lab, t0) in enumerate([("Verhalten", 2.9), ("Mitarbeit", 3.7), ("Leistung", 4.6)]):
        p = ease((TA - t0) / 0.35)
        if p <= 0: continue
        y = 520 + k * 110; ox = int((1 - p) * 60)
        rrect(L, 70 + ox, y - 40, 470 + ox, y + 40, 16, fill=PAPER, line=INK, th=4)
        TXT.append((100 + ox, y, lab, BODY(34, "SemiBold"), fade(INK, PAPER, p), "lm"))
    for k in range(3):
        p = ease((TA - 6.9 - k * 0.3) / 0.4)
        if p <= 0: continue
        x = 610 + k * 36; y = 480 + k * 40 + int((1 - p) * 60)
        sheet(L, x, y, 340, 230, 2)
    pp = ease((TA - 9.0) / 0.4)
    if pp > 0:
        rrect(L, 610 + 72, 480 + 80, 610 + 72 + 340, 480 + 80 + 230, 12, fill=None, line=MINT, th=8)
        heart(L, 610 + 72 + 280, 480 + 80 + 40, int(70 * pp))
    pc = ease((TA - 10.0) / 0.5)
    if pc > 0:
        calendar(L, 320, 880 + int((1 - pc) * 50), 440, 230, mark=pc, ok=1.0)
    return L
def s6(L):
    bg = WHITE
    headline(bg, INK, ["Es spricht", "sich rum"], 190, 70, [0.0, 0.4], lh=88)
    xs = [180, 400, 620, 860]
    for k, x in enumerate(xs): person(L, x, 980 + int(4 * math.sin(TA * 2 + k)), 70, DG if k != 2 else PARENT)
    for k, (x, t0) in enumerate([(180, 1.6), (400, 2.0), (860, 2.4)]):
        p = ease((TA - t0) / 0.3)
        if p > 0:
            y0 = 760 - int(8 * (1 - p)); rrect(L, x - 55, y0 - 55, x + 55, y0 + 40, 22, fill=PAPER, line=INK, th=4)
            TXT.append((x, y0 - 8, "!", HEAD(52), fade(MINT, PAPER, p), "mm"))
    pl = ease((TA - 3.9) / 0.4)
    if pl > 0:
        sheet(L, 560, 640 - int((1 - pl) * 40), 120, 90, 0)
        heart(L, 680, 650, int(50 * pl))
    ps = ease((TA - 5.5) / 0.4)
    if ps > 0:
        star(L, 620, 520 - int((1 - ps) * 40), int(70 * ps), GOLD)
    return L
def s7(L):
    bg = WHITE
    headline(bg, INK, ["Die Reaktion", "der Schüler"], 190, 70, [0.0, 0.4], lh=88)
    person(L, 220, 1060 + int(4 * math.sin(TA * 2)), 90, MINT)
    pa = ease((TA - 1.8) / 0.35)
    if pa > 0:
        bubble(L, 60, 450, 1020, 800, 150, PAPER, INK)
        reveal(L, ["Meine Mama hat mir den Brief gezeigt."], 100, 500, 40, INK, (TA - 2.0) / 1.8, PAPER, lh=60, w=880)
        reveal(L, ["Ich hatte erst Angst,"], 100, 600, 40, INK, (TA - 4.0) / 1.3, PAPER, lh=60, w=880)
        reveal(L, ["dann stand was Tolles drin."], 100, 690, 40, INK, (TA - 5.4) / 1.4, PAPER, lh=60, w=880)
    ps = ease((TA - 6.4) / 0.4)
    if ps > 0: heart(L, 220, 880 - int(6 * math.sin(TA * 5)), int(110 * ps))
    return L
def s8(L):
    bg = DG
    headline(bg, WHITE, ["Welche Briefe", "schreibst du", "an Eltern?"], 190, 74, [0.0, 0.7, 1.4], lh=90)
    p = ease((TA - 2.9) / 0.5)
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
PATH = {}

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
        pts = {1: [0.0, 4.6], 2: [2.0, 6.5], 3: [1.0, 4.2], 4: [3.0, 6.0, 10.5], 5: [4.0, 8.0, 10.6], 6: [2.5, 5.0, 6.0], 7: [3.0, 6.9], 8: [3.8]}
        for i, tl in pts.items():
            for t in tl: cv2.imwrite(f"stills/s{i}_{t}.png", cv2.cvtColor(frame(i, t), cv2.COLOR_RGB2BGR))
    else:
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS),
            "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "stumm.mp4"], stdin=subprocess.PIPE)
        for i in range(1, 9):
            for f in range(int(FPS * DUR[i - 1])):
                proc.stdin.write(frame(i, (f / FPS - A0) * K).tobytes())
        proc.stdin.close(); proc.wait(); print("fertig", sum(DUR))
