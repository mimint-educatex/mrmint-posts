import sys, math, cv2, numpy as np, subprocess, os
sys.path.insert(0, "/home/claude/mrmint-posts/tools"); sys.path.insert(0, "/home/claude/test-holz/z2")
from mrmint_mint2 import BODY, HEAD
from PIL import Image, ImageDraw
from words_z2 import chunks
W, H = 1080, 1350; FPS = 30
DG = (16, 72, 57); WHITE = (255, 255, 255); MINT = (44, 168, 158); INK = (18, 26, 24)
GREY = (150, 160, 157); GREYL = (226, 231, 229); RED = (200, 70, 60); PAPER = (246, 248, 247)
AA = cv2.LINE_AA
AUD = [2.926, 9.482, 10.762, 8.281, 8.829, 6.034, 4.441]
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


def moon(L, cx, cy, r, bg, col=WHITE):
    cv2.circle(L, (cx, cy), r, col, -1, AA); cv2.circle(L, (cx + int(r * 0.4), cy - int(r * 0.25)), int(r * 0.9), bg, -1, AA)
def clock(L, cx, cy, r, ang_min, ang_hour, col, th=8):
    cv2.circle(L, (cx, cy), r, col, th, AA)
    for k in range(12):
        a = math.radians(k * 30); cv2.line(L, (int(cx + (r - 22) * math.cos(a)), int(cy + (r - 22) * math.sin(a))), (int(cx + (r - 8) * math.cos(a)), int(cy + (r - 8) * math.sin(a))), col, 4, AA)
    for ang, ln, t in [(ang_hour, r * 0.5, 9), (ang_min, r * 0.78, 6)]:
        a = math.radians(ang); cv2.line(L, (cx, cy), (int(cx + ln * math.cos(a)), int(cy + ln * math.sin(a))), col, t, AA)
    cv2.circle(L, (cx, cy), 9, col, -1, AA)
def s1(L):
    bg = DG
    headline(bg, WHITE, ["Mache nicht diese", "Fehler vor deiner", "Lehrprobe."], 190, 74, [-5, -5, -5], lh=90)
    p = ease((TA + 0.5) / 1.8); cv2.rectangle(L, (80, 478), (80 + 76 + int(300 * p), 484), MINT, -1, AA)
    clock(L, 540, 900, 170, -90 + TA * 90, -60, WHITE)
    moon(L, 860, 690 + int(7 * math.sin(TA * 2.6)), 64, bg)
    for k, (x, y) in enumerate([(780, 600), (940, 640), (700, 700), (900, 790), (200, 700), (260, 620)]):
        cv2.circle(L, (x, y), int(3 + 2.2 * (math.sin(TA * 4 + k * 1.7) * 0.5 + 0.5)), WHITE, -1, AA)
    return L
def laptop(L, x0, x1, yb, h, col=INK):
    h = int(h)
    rrect(L, x0 - 30, yb, x1 + 30, yb + 34, 12, fill=col)
    if h > 6:
        rrect(L, x0, yb - h, x1, yb, 14, fill=col)
        rrect(L, x0 + 16, yb - h + 16, x1 - 16, yb - 12, 8, fill=(34, 52, 48))
        for k in range(4):
            yy = int(yb - h + 40 + k * 46)
            if yy < yb - 30:
                cv2.line(L, (x0 + 46, yy), (x0 + 46 + [200, 280, 150, 240][k], yy), MINT, 7, AA)
def s2(L):
    bg = WHITE
    headline(bg, INK, ["Fehler 1:", "Bis spät arbeiten"], 190, 66, [0.0, 0.5], lh=82)
    c = ease((TA - 4.56) / 0.8); laptop(L, 300, 780, 920, 300 * (1 - c))
    pm = ease((TA - 6.68) / 0.5)
    if pm > 0:
        moon(L, 820, 590, int(58 * pm), WHITE, DG)
        for k, (zx, zy, zs) in enumerate([(900, 520, 40), (940, 470, 52), (990, 410, 64)]):
            q = ease((TA - 7.0 - k * 0.25) / 0.3)
            if q > 0: TXT.append((zx - 60, zy - int(8 * math.sin(TA * 3 + k)), "Z", HEAD(zs), fade(MINT, WHITE, q), "mm"))
    pa = ease((TA - 7.72) / 0.5)
    if pa > 0:
        cx, cy = 260, 650; w = 7 * math.sin(TA * 30) if TA < 9.4 else 0
        cv2.circle(L, (cx, cy), 70, fade(INK, WHITE, pa), 7, AA)
        for sgn in (-1, 1): cv2.circle(L, (cx + sgn * 52, int(cy - 58 + w * sgn)), 18, fade(MINT, WHITE, pa), -1, AA)
        cv2.line(L, (cx, cy), (cx, cy - 40), INK, 6, AA); cv2.line(L, (cx, cy), (cx + 28, cy), INK, 6, AA)
    return L
def s3(L):
    bg = WHITE
    headline(bg, INK, ["Fehler 2:", "Alles im Kopf behalten"], 190, 66, [0.0, 0.5], lh=82)
    hx, hy = 270, 760
    cv2.circle(L, (hx, hy), 95, INK, 6, AA)
    fo = 1 - ease((TA - 8.4) / 0.8)
    pf = ease((TA - 1.2) / 0.5)
    for k, lab in enumerate(["?", "!", "?", "!"]):
        a = TA * 1.3 + k * 1.57
        x = hx + int(150 * math.cos(a)); y = hy - 30 + int(70 * math.sin(a * 1.2))
        al = pf * fo
        if al > 0.02:
            cv2.circle(L, (x, y), 26, fade(GREYL, WHITE, al), -1, AA); TXT.append((x, y, lab, HEAD(30), fade(GREY, WHITE, al), "mm"))
    cv2.circle(L, (hx - 32, hy - 15), 9, INK, -1, AA); cv2.circle(L, (hx + 32, hy - 15), 9, INK, -1, AA)
    sm = ease((TA - 8.4) / 0.8)
    cv2.ellipse(L, (hx, hy + 30), (34, int(8 + 18 * sm)), 0, 0, 180 if sm > 0.05 else 0, INK, 6, AA) if sm > 0.05 else cv2.line(L, (hx - 30, hy + 38), (hx + 30, hy + 38), INK, 6, AA)
    pn = ease((TA - 3.36) / 0.6)
    if pn > 0:
        ox = int((1 - pn) * 120)
        rrect(L, 520 + ox, 560, 990 + ox, 1030, 18, fill=PAPER, line=INK, th=4)
        TXT.append((560 + ox, 590, "MORGEN", BODY(24, "SemiBold"), MINT, "la"))
        items = [("Material", 5.5), ("Tasche", 6.3), ("Wecker", 7.0)]
        for k, (lab, t0) in enumerate(items):
            y = 690 + k * 110
            rrect(L, 560 + ox, y, 604 + ox, y + 44, 8, fill=WHITE, line=INK, th=4)
            reveal(L, [lab], 630 + ox, y - 2, 38, INK, (TA - t0) / 0.7, PAPER, lh=50, w=330)
            tk = 8.6 + k * 0.5
            if TA > tk: check(L, 582 + ox, y + 24, 36, MINT, 8, ease((TA - tk) / 0.3))
    return L
def s4(L):
    bg = WHITE
    headline(bg, INK, ["Fehler 3:", "Schülern misstrauen"], 190, 66, [0.0, 0.5], lh=82)
    tx, ty = 250, 760
    dots = [(520 + (k % 4) * 130, 600 + (k // 4) * 140) for k in range(12)]
    for k, (x, y) in enumerate(dots):
        p = ease((TA - 1.4 - k * 0.07) / 0.3)
        if p > 0:
            q = ease((TA - 3.28 - k * 0.05) / 0.5)
            if q > 0: cv2.line(L, (tx + 60, ty), (int(lerp(tx + 60, x, q)), int(lerp(ty, y, q))), MINT, 4, AA)
    for k, (x, y) in enumerate(dots):
        p = ease((TA - 1.4 - k * 0.07) / 0.3)
        if p <= 0: continue
        pulse = 1 + 0.18 * math.sin((TA - 4.2) * 6 + k) if 4.2 < TA < 6.2 else 1
        good = TA > 5.6
        cv2.circle(L, (x, y), int(30 * p * pulse), MINT if good else GREYL, -1, AA)
        if not good: cv2.circle(L, (x, y), int(30 * p), GREY, 3, AA)
        else: check(L, x, y, 28, WHITE, 5, ease((TA - 5.6 - k * 0.04) / 0.25))
    cv2.circle(L, (tx, ty), 58, DG, -1, AA)
    pp = ease((TA - 6.5) / 0.4)
    if pp > 0:
        cx, cy = 250, 980; r = int(60 * pp)
        cv2.circle(L, (cx, cy), r, fade(INK, WHITE, pp), 6, AA)
        cv2.circle(L, (cx - 20, cy - 12), 6, INK, -1, AA); cv2.circle(L, (cx + 20, cy - 12), 6, INK, -1, AA)
        sm = ease((TA - 7.64) / 0.5)
        cv2.ellipse(L, (cx, cy + 6), (28, int(6 + 22 * sm)), 0, 0, 180, INK, 5, AA)
    return L
def s5(L):
    bg = WHITE
    headline(bg, INK, ["Fehler 4:", "Angst vor dem Anfang"], 190, 66, [0.0, 0.5], lh=82)
    y0 = 830
    cv2.circle(L, (150, y0), 22, MINT, -1, AA); cv2.circle(L, (150, y0), 22, INK, 3, AA)
    TXT.append((150, y0 + 60, "START", BODY(24, "SemiBold"), MINT, "mm"))
    p1 = min(max((TA - 3.36) / 2.1, 0), 1)
    if p1 > 0:
        pts = [(int(150 + 250 * t / 80), int(y0 + (36 if k % 2 else -36) * (1 if t < 78 else 0))) for k, t in enumerate(range(0, int(80 * p1) + 1, 2))]
        pts = [(150, y0)] + pts
        if len(pts) > 1: cv2.polylines(L, [np.array(pts, np.int32)], False, RED, 6, AA)
        TXT.append((275, y0 - 110, "DAVOR", BODY(26, "SemiBold"), RED, "mm"))
    p2 = min(max((TA - 5.68) / 2.8, 0), 1)
    if p2 > 0:
        pts = [(int(400 + 560 * t), int(y0 + 46 * math.sin(t * 14))) for t in np.linspace(0, p2, 80)]
        cv2.polylines(L, [np.array(pts, np.int32)], False, MINT, 8, AA)
        TXT.append((680, y0 - 110, "DANACH: FLOW", BODY(26, "SemiBold"), MINT, "mm"))
    return L
def cloud(L, cx, cy, col):
    for dx, dy, r in [(-60, 10, 48), (0, -14, 62), (64, 10, 50)]: cv2.circle(L, (cx + dx, cy + dy), r, col, -1, AA)
    cv2.rectangle(L, (cx - 60, cy + 10), (cx + 64, cy + 58), col, -1, AA)
def s6(L):
    bg = WHITE
    headline(bg, INK, ["Gib dein Bestes."], 190, 66, [0.0])
    pc = ease((TA - 1.4) / 0.5)
    if pc > 0:
        cx, cy = 300, 660 + int(6 * math.sin(TA * 2)); cloud(L, cx, cy, fade((190, 198, 196), WHITE, pc))
        for k in range(5):
            ph = (TA * 1.6 + k * 0.37) % 1.0
            x = cx - 70 + k * 36; y = cy + 70 + int(ph * 110)
            cv2.line(L, (x, y), (x - 6, y + 22), fade(GREY, WHITE, pc * (1 - ph)), 4, AA)
        for k in range(3):
            yy = 600 + k * 40; xx = 560 + int((TA * 150 + k * 90) % 400)
            cv2.line(L, (xx, yy), (xx + 80, yy), fade(GREYL, WHITE, pc), 5, AA)
    pk = ease((TA - 4.28) / 0.5)
    if pk > 0:
        cx, cy = 540, 1000; cv2.circle(L, (cx, cy), int(110 * pk), MINT, -1, AA)
        check(L, cx, cy, 120, WHITE, 16, ease((TA - 4.4) / 0.5))
        TXT.append((540, 1150, "BESTANDEN", BODY(34, "SemiBold"), fade(MINT, WHITE, ease((TA - 5.2) / 0.4)), "mm"))
    return L
def s7(L):
    bg = DG
    headline(bg, WHITE, ["Welcher Tipp hat dir", "vor deiner Lehrprobe", "geholfen?"], 190, 74, [0.0, 1.0, 2.1], lh=90)
    p = ease((TA - 3.0) / 0.5)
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
ZOOM = {5: (3.3, 5.5, 6.6, 1.13, (275, 830)), 6: (4.2, 5.4, 6.6, 1.10, (540, 1000))}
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
        pts = {1: [0.0, 2.5], 2: [2.0, 5.5, 8.2], 3: [6.5, 9.5], 4: [4.5, 7.8], 5: [5.5, 8.5], 6: [2.5, 5.5], 7: [3.8]}
        for i, tl in pts.items():
            for t in tl: cv2.imwrite(f"stills/s{i}_{t}.png", cv2.cvtColor(frame(i, t), cv2.COLOR_RGB2BGR))
    else:
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS),
            "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "stumm.mp4"], stdin=subprocess.PIPE)
        for i in range(1, 8):
            for f in range(int(FPS * DUR[i - 1])):
                proc.stdin.write(frame(i, (f / FPS - A0) * K).tobytes())
        proc.stdin.close(); proc.wait(); print("fertig", sum(DUR))
