import sys, math, cv2, numpy as np, subprocess, os
sys.path.insert(0, "/home/claude/mrmint-posts/tools"); sys.path.insert(0, "/home/claude/test-holz/z3")
from mrmint_mint2 import BODY, HEAD
from PIL import Image, ImageDraw
from words_z3 import chunks
W, H = 1080, 1350; FPS = 30
DG = (16, 72, 57); WHITE = (255, 255, 255); MINT = (44, 168, 158); INK = (18, 26, 24)
GREY = (150, 160, 157); GREYL = (226, 231, 229); RED = (200, 70, 60); PAPER = (246, 248, 247)
AA = cv2.LINE_AA
AUD = [3.631, 4.362, 14.524, 10.527, 8.594, 4.441, 4.284]
A0 = 0.4; TAIL = 0.9; K = 1.08
DUR = [A0 + a / K + TAIL for a in AUD]
SLIDE_Y = 170; CAPY = 1345; SH = 1090
dark = {1, 7}
SUBS = {i: chunks(i) for i in range(1, 8)}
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
def s1(L):
    bg = DG
    headline(bg, WHITE, ["Vergleich dich im", "Referendariat nicht", "ständig mit anderen."], 190, 70, [-5, -5, -5], lh=88)
    p = ease((TA + 0.5) / 1.8); cv2.rectangle(L, (80, 470), (80 + 76 + int(300 * p), 476), MINT, -1, AA)
    tilt = 11 * math.sin(TA * 1.9)
    balance(L, 540, 720, tilt, WHITE)
    return L
def s2(L):
    bg = WHITE
    headline(bg, INK, ["Austausch", "tut gut"], 190, 66, [0.0, 0.4], lh=82)
    for k, (cx, col) in enumerate([(270, MINT), (810, DG)]):
        person(L, cx, 900 + int(5 * math.sin(TA * 2 + k)), 110, col)
    # Sprechblasen im Wechsel
    pb1 = ease((TA - 0.9) / 0.4); pb2 = ease((TA - 2.2) / 0.4)
    if pb1 > 0:
        bubble(L, 110, 500, 560, 700, 220, PAPER, INK)
        TXT.append((335, 600, "Problem!", HEAD(54), fade(RED, PAPER, pb1), "mm"))
    if pb2 > 0:
        bubble(L, 520, 640, 970, 840, 780, PAPER, INK)
        TXT.append((745, 740, "Kenn ich!", HEAD(54), fade(MINT, PAPER, pb2), "mm"))
    pl = ease((TA - 3.3) / 0.6)
    if pl > 0:
        cv2.line(L, (380, 1010), (int(lerp(380, 700, pl)), 1010), MINT, 8, AA)
        cv2.circle(L, (380, 1010), 12, MINT, -1, AA); cv2.circle(L, (int(lerp(380, 700, pl)), 1010), 12, MINT, -1, AA)
    return L
def s3(L):
    bg = WHITE
    headline(bg, INK, ["Nicht alles ist", "vergleichbar"], 190, 66, [0.0, 0.4], lh=82)
    rows = [("Mentoren", 2.6), ("Schule", 3.92), ("Abläufe", 5.04), ("Erwartungen", 6.32), ("Schülerschaft", 8.64)]
    fo = 1 - 0.55 * ease((TA - 9.9) / 0.6)
    for k, (lab, t0) in enumerate(rows):
        y = 420 + k * 120; p = ease((TA - t0) / 0.35)
        if p <= 0: continue
        big = (k == 4)
        col = fade(MINT if big else INK, WHITE, p * (1 if big else fo))
        TXT.append((80 + int((1 - p) * 40), y, lab, HEAD(56 if big else 46), col, "lm"))
        cv2.circle(L, (500, y), 0, col, -1)
        sx = 560 if k < 4 else 620
        cv2.line(L, (sx, y - 20), (sx + 56, y - 20), col, 7, AA); cv2.line(L, (sx, y + 4), (sx + 56, y + 4), col, 7, AA)
        cv2.line(L, (sx + 8, y + 24), (sx + 48, y - 44), col, 7, AA)
    pb = ease((TA - 10.6) / 1.4)
    if pb > 0:
        base = 1090
        cv2.line(L, (700, base), (1010, base), INK, 5, AA)
        h1 = int(200 * pb); h2 = int(330 * pb)
        cv2.rectangle(L, (720, base - h1), (820, base), (200, 208, 206), -1, AA)
        cv2.rectangle(L, (900, base - h2), (1000, base), MINT, -1, AA)
        if pb > 0.9:
            TXT.append((770, base + 28, "du", BODY(28, "SemiBold"), GREY, "mm")); TXT.append((950, base + 28, "andere", BODY(28, "SemiBold"), MINT, "mm"))
    return L
def doc(L, x0, y0, x1, y1, hl=0.0, lines=4):
    rrect(L, x0, y0, x1, y1, 16, fill=PAPER, line=INK, th=4)
    TXT.append((x0 + 30, y0 + 30, "UNTERRICHTSENTWURF", BODY(24, "SemiBold"), GREY, "la"))
    for k in range(lines):
        yy = y0 + 100 + k * 62
        col = fade(MINT, PAPER, hl) if k == 0 else GREYL
        if k == 0 and hl > 0:
            rrect(L, x0 + 24, yy - 24, x1 - 24, yy + 24, 10, fill=fade((205, 238, 233), PAPER, hl))
        if k > 0 or hl <= 0.02: cv2.line(L, (x0 + 40, yy), (x1 - 40 - (k * 50 if k else 0), yy), col if k == 0 else GREYL, 8, AA)
def s4(L):
    bg = WHITE
    headline(bg, INK, ["Keine Stunden", "von anderen"], 190, 66, [0.0, 0.4], lh=82)
    a_out = 1 - ease((TA - 2.9) / 0.4)
    if a_out > 0.02:
        pa = ease((TA - 0.2) / 0.4)
        c = fade(INK, WHITE, a_out * pa); cg = fade(GREY, WHITE, a_out * pa)
        rrect(L, 120, 470, 330, 700, 14, fill=fade(PAPER, WHITE, a_out * pa), line=c, th=4)
        for k in range(4): cv2.line(L, (150, 520 + k * 46), (300 - k * 20, 520 + k * 46), cg, 7, AA)
        ar = ease((TA - 0.5) / 0.5); cv2.arrowedLine(L, (360, 585), (int(lerp(360, 640, ar)), 585), c, 8, AA, tipLength=0.25)
        person(L, 800, 650, 80, c)
        px = ease((TA - 0.88) / 0.3)
        if px > 0:
            cx, cy = 500, 585
            cv2.line(L, (cx - int(70 * px), cy - int(70 * px)), (cx + int(70 * px), cy + int(70 * px)), RED, 14, AA)
            cv2.line(L, (cx + int(70 * px), cy - int(70 * px)), (cx - int(70 * px), cy + int(70 * px)), RED, 14, AA)
    b = ease((TA - 3.0) / 0.5)
    if b > 0:
        tx, ty = 260, 590
        dots = [(560 + (k % 4) * 120, 480 + (k // 4) * 110) for k in range(8)]
        for k, (x, y) in enumerate(dots):
            q = ease((TA - 3.1 - k * 0.12) / 0.3)
            if q > 0:
                cv2.line(L, (tx + 60, ty), (int(lerp(tx + 60, x, q)), int(lerp(ty, y, q))), MINT, 4, AA)
                cv2.circle(L, (x, y), int(28 * q), MINT, -1, AA)
        person(L, tx, ty + 30, 60, DG)
    pc = ease((TA - 5.0) / 0.5)
    if pc > 0:
        oy = int((1 - pc) * 50)
        doc(L, 140, 770 + oy, 940, 1090 + oy, ease((TA - 7.2) / 0.5), lines=4)
        hh = ease((TA - 7.2) / 0.5)
        if hh > 0: TXT.append((180, 870 + oy, "1  Die Klasse", HEAD(34), fade(DG, (205, 238, 233), hh), "lm"))
    pe = ease((TA - 9.4) / 0.5)
    if pe > 0:
        cx, cy = 840, 960; r = 46
        cv2.ellipse(L, (cx, cy), (int(64 * pe), int(36 * pe)), 0, 0, 360, WHITE, -1, AA); cv2.ellipse(L, (cx, cy), (int(64 * pe), int(36 * pe)), 0, 0, 360, INK, 5, AA)
        cv2.circle(L, (cx + int(14 * math.sin(TA * 3)), cy), int(17 * pe), INK, -1, AA)
    return L
def piece(L, x, y, w, h, col, notch):
    rrect(L, x, y, x + w, y + h, 24, fill=col)
    if notch == 1: cv2.circle(L, (x + w, y + h // 2), 34, col, -1, AA)
    else: cv2.circle(L, (x, y + h // 2), 34, WHITE, -1, AA)
def s5(L):
    bg = WHITE
    headline(bg, INK, ["Starke Klasse,", "bessere Stunde?"], 190, 66, [0.0, 0.4], lh=82)
    f1 = 1 - ease((TA - 5.9) / 0.4)
    if f1 > 0.02:
        p0 = ease((TA - 0.5) / 0.4)
        for k in range(10):
            x = 140 + (k % 5) * 100; y = 560 + (k // 5) * 100
            cv2.circle(L, (x, y), int(30 * p0 * f1), MINT, -1, AA)
        for k, lab in enumerate(["M1", "M2", "M3"]):
            t0 = [2.16, 2.6, 3.0][k]; q = ease((TA - t0) / 0.35)
            if q > 0:
                x0 = 700 + k * 110
                rrect(L, x0 - 45, 520, x0 + 45, 620, 14, fill=fade(PAPER, WHITE, f1), line=fade(INK, WHITE, f1 * q), th=4)
                TXT.append((x0, 570, lab, HEAD(34), fade(DG, WHITE, f1 * q), "mm"))
        s = stamp(L, "NICHT BESSER", 540, 860, -6, RED, ease((TA - 5.0) / 0.4) * f1)
        L[:] = s
    q2 = ease((TA - 6.0) / 0.4)
    if q2 > 0:
        slide = ease((TA - 6.6) / 1.2); dx = int((1 - slide) * 150)
        piece(L, 240 - dx, 600, 300, 200, DG, 1); piece(L, 540 + dx, 600, 300, 200, MINT, 2)
        TXT.append((390 - dx, 700, "Methode", BODY(34, "SemiBold"), WHITE, "mm")); TXT.append((700 + dx, 700, "Klasse", BODY(34, "SemiBold"), WHITE, "mm"))
        check(L, 540, 960, 120, MINT, 16, ease((TA - 8.05) / 0.5))
    return L
def s6(L):
    bg = WHITE
    headline(bg, INK, ["Engagiert wirken", "heißt nicht besser"], 190, 66, [0.0, 0.4], lh=82)
    pp = ease((TA - 0.8) / 0.4)
    if pp > 0:
        person(L, 280, 900 + int(8 * math.sin(TA * 4)), 120, MINT)
        sparks(L, 280, 770, 100, fade(MINT, WHITE, pp), n=10, p=0.6 + 0.4 * math.sin(TA * 7), rot=TA * 0.8)
    pn = ease((TA - 1.8) / 0.4)
    if pn > 0:
        rrect(L, 600, 640, 960, 940, 24, fill=PAPER, line=INK, th=4)
        TXT.append((780, 700, "NOTE", BODY(30, "SemiBold"), GREY, "mm"))
        TXT.append((780, 820, "?", HEAD(130), fade(INK, PAPER, pn), "mm"))
        ar = ease((TA - 2.2) / 0.4)
        cv2.arrowedLine(L, (420, 800), (int(lerp(420, 570, ar)), 800), INK, 8, AA, tipLength=0.3)
        px = ease((TA - 2.5) / 0.3)
        if px > 0:
            cx, cy = 495, 800
            cv2.line(L, (cx - int(60 * px), cy - int(60 * px)), (cx + int(60 * px), cy + int(60 * px)), RED, 14, AA)
            cv2.line(L, (cx + int(60 * px), cy - int(60 * px)), (cx - int(60 * px), cy + int(60 * px)), RED, 14, AA)
    return L
def s7(L):
    bg = DG
    headline(bg, WHITE, ["Hast du dich im", "Referendariat schon", "mal verglichen?"], 190, 74, [0.0, 0.7, 1.4], lh=90)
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
SCENES = {1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7}
ZOOM = {}
def zoom(L, i, ta):
    if i not in ZOOM: return L
    a, b, c, mx, (fx, fy) = ZOOM[i]
    s = 1 + (mx - 1) * (ease((ta - a) / (b - a)) - ease((ta - b) / (c - b)))
    if s <= 1.001: return L
    R0, R1 = 500, 1130; R = L[R0:R1]; h0 = R1 - R0
    w, h = W / s, h0 / s; x0 = min(max(fx - w / 2, 0), W - w); y0 = min(max(fy - R0 - h / 2, 0), h0 - h)
    M = np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]])
    out = L.copy(); out[R0:R1] = cv2.warpAffine(R, M, (W, h0), flags=cv2.INTER_LINEAR); return out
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
        pts = {1: [0.0, 1.5], 2: [1.5, 3.8], 3: [3.0, 9.0, 12.5], 4: [1.5, 4.0, 8.0, 10.2], 5: [3.0, 5.6, 8.5], 6: [0.5, 3.0], 7: [3.5]}
        for i, tl in pts.items():
            for t in tl: cv2.imwrite(f"stills/s{i}_{t}.png", cv2.cvtColor(frame(i, t), cv2.COLOR_RGB2BGR))
    else:
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS),
            "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "stumm.mp4"], stdin=subprocess.PIPE)
        for i in range(1, 8):
            for f in range(int(FPS * DUR[i - 1])):
                proc.stdin.write(frame(i, (f / FPS - A0) * K).tobytes())
        proc.stdin.close(); proc.wait(); print("fertig", sum(DUR))
