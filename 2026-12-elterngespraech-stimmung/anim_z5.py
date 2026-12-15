import sys, math, cv2, numpy as np, subprocess, os
sys.path.insert(0, "/home/claude/mrmint-posts/tools"); sys.path.insert(0, "/home/claude/test-holz/z5")
from mrmint_mint2 import BODY, HEAD
from PIL import Image, ImageDraw
from words_z5 import chunks
W, H = 1080, 1350; FPS = 30
DG = (16, 72, 57); WHITE = (255, 255, 255); MINT = (44, 168, 158); INK = (18, 26, 24)
GREY = (150, 160, 157); GREYL = (226, 231, 229); RED = (200, 70, 60); PAPER = (246, 248, 247)
AA = cv2.LINE_AA
AUD = [2.926, 6.557, 4.650, 5.904, 6.557, 5.303, 4.258]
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
def cup(L, cx, by, steam=True):
    rrect(L, cx - 60, by - 100, cx + 60, by, 14, fill=PAPER, line=INK, th=5)
    cv2.ellipse(L, (cx + 66, by - 55), (30, 32), 0, -90, 90, INK, 6, AA)
    cv2.rectangle(L, (cx - 52, by - 94), (cx + 52, by - 70), MINT, -1, AA)
    if steam:
        for k in range(3):
            pts = np.array([(cx - 28 + k * 28 + 9 * math.sin(TA * 3 + yy * 0.07 + k), by - 120 - yy) for yy in range(0, 80, 6)], np.int32)
            cv2.polylines(L, [pts], False, GREY, 5, AA)
def s1(L):
    bg = DG
    headline(bg, WHITE, ["Schwieriges", "Elterngespräch?", "So läuft es gut."], 190, 76, [-5, -5, -5], lh=96)
    p = ease((TA + 0.5) / 1.8); cv2.rectangle(L, (80, 640), (80 + 76 + int(300 * p), 646), MINT, -1, AA)
    b1 = int(8 * math.sin(TA * 2.4)); b2 = int(8 * math.sin(TA * 2.4 + 1.6))
    person(L, 300, 960 + b1, 110, WHITE); person(L, 780, 960 + b2, 110, MINT)
    pk = ease((TA - 1.9) / 0.5)
    if pk < 1:
        zz = [(420 + k * 40, 850 + (30 if k % 2 else -30) * math.sin(TA * 9 + k) ) for k in range(8)]
        cv2.polylines(L, [np.array(zz, np.int32)], False, fade(RED, bg, 1 - pk), 8, AA)
    if pk > 0:
        check(L, 540, 850, 130, MINT, 16, min(pk * 1.3, 1)); heart(L, 540, 720 - int(20 * pk), int(70 * pk), MINT)
    return L
def s2(L):
    bg = WHITE
    headline(bg, INK, ["Getränke", "und Snacks"], 190, 70, [0.0, 0.4], lh=88)
    cv2.line(L, (100, 1010), (980, 1010), INK, 10, AA)
    pc = ease((TA - 2.7) / 0.5)
    if pc > 0:
        oy = int((1 - pc) * 80)
        cup(L, 200, 1000 - oy, pc > 0.9); cup(L, 380, 1000 - oy, pc > 0.9)
    pp = ease((TA - 3.9) / 0.5)
    if pp > 0:
        oy = int((1 - pp) * 80); cx, cy = 830, 990 - oy
        cv2.ellipse(L, (cx, cy), (150, 28), 0, 0, 360, INK, 5, AA); cv2.ellipse(L, (cx, cy - 4), (144, 24), 0, 0, 360, PAPER, -1, AA)
        for k, (dx, dy) in enumerate([(-70, -26), (0, -40), (70, -26)]):
            cv2.circle(L, (cx + dx, cy + dy), 38, (214, 168, 98), -1, AA); cv2.circle(L, (cx + dx, cy + dy), 38, (160, 110, 50), 4, AA)
            for q in range(3): cv2.circle(L, (cx + dx - 14 + q * 14, cy + dy - 8 + (q % 2) * 16), 5, (110, 70, 30), -1, AA)
    person(L, 560, 960, 95, PARENT)
    ps = ease((TA - 6.4) / 0.35)
    if ps > 0: heart(L, 560, 770 - int(6 * math.sin(TA * 5)), int(120 * ps))
    return L
def s3(L):
    bg = WHITE
    headline(bg, INK, ["Das Wohl", "des Kindes"], 190, 70, [0.0, 0.4], lh=88)
    b = int(5 * math.sin(TA * 2))
    person(L, 240, 930 + b, 100, DG); person(L, 840, 930 - b, 100, PARENT); person(L, 540, 1010, 56, MINT)
    ph = ease((TA - 3.8) / 0.5)
    if ph > 0:
        pulse = 1 + 0.06 * math.sin(TA * 6)
        heart(L, 540, 760, int(120 * ph * pulse), MINT)
        pl = ease((TA - 4.4) / 0.5)
        cv2.line(L, (330, 800), (330 + int(110 * pl), 800 - int(10 * pl)), MINT, 6, AA)
        cv2.line(L, (750, 800), (750 - int(110 * pl), 800 - int(10 * pl)), MINT, 6, AA)
    return L
def s4(L):
    bg = WHITE
    headline(bg, INK, ["Starte", "freundlich"], 190, 70, [0.0, 0.4], lh=88)
    person(L, 230, 1060 + int(4 * math.sin(TA * 2)), 90, DG); person(L, 850, 1060, 90, PARENT)
    pa = ease((TA - 2.7) / 0.35)
    if pa > 0:
        bubble(L, 60, 450, 840, 640, 140, PAPER, INK)
        reveal(L, ["Hallo, ich freue mich,"], 100, 480, 40, INK, (TA - 2.88) / 1.25, PAPER, lh=56, w=700)
        reveal(L, ["Sie zu sehen."], 100, 548, 40, INK, (TA - 4.19) / 0.9, PAPER, lh=56, w=700)
    pb = ease((TA - 5.1) / 0.35)
    if pb > 0:
        bubble(L, 220, 700, 1000, 830, 300, PAPER, INK)
        reveal(L, ["Wie kann ich Ihnen helfen?"], 262, 735, 40, INK, (TA - 5.2) / 1.0, PAPER, lh=56, w=700)
    if TA > 6.2: heart(L, 975, 1000 - int(10 * math.sin(TA * 4)), 50, MINT)
    return L
def s5(L):
    bg = WHITE
    headline(bg, INK, ["Oder so:"], 190, 70, [0.0], lh=88)
    person(L, 230, 1090 + int(4 * math.sin(TA * 2)), 85, DG); person(L, 850, 1090, 85, PARENT)
    pa = ease((TA - 0.9) / 0.35)
    if pa > 0:
        bubble(L, 60, 400, 1020, 850, 140, PAPER, INK)
        spans = [(1.2, 2.5), (2.6, 4.0), (4.04, 5.2), (5.2, 6.1), (6.16, 7.1)]
        lines = ["Es gibt ein, zwei Dinge,", "über die wir reden müssen,", "weil mir die Leistungen", "Ihres Kindes sehr am", "Herzen liegen."]
        for k, ((s0, e0), ln) in enumerate(zip(spans, lines)):
            reveal(L, [ln], 110, 445 + k * 66, 42, INK, (TA - s0) / max(e0 - s0, 0.3), PAPER, lh=60, w=840)
    ph = ease((TA - 6.5) / 0.5)
    if ph > 0: heart(L, 540, 960, int(90 * ph * (1 + 0.06 * math.sin(TA * 6))), MINT)
    return L
def s6(L):
    bg = WHITE
    headline(bg, INK, ["Achte auf", "deine Wortwahl"], 190, 70, [0.0, 0.4], lh=88)
    pw = ease((TA - 3.8) / 0.7)
    bubble(L, 70, 470, 720, 780, 200, PAPER, INK)
    for k, w in enumerate([520, 440, 300]):
        cv2.line(L, (110, 540 + k * 80), (110 + w, 540 + k * 80), fade(MINT, GREYL, pw), 14, AA)
    if pw > 0.3: heart(L, 620, 700, int(50 * pw), MINT)
    person(L, 230, 1060 + int(4 * math.sin(TA * 2)), 90, DG)
    pc = ease((TA - 4.5) / 0.5)
    person(L, 850, 980, 70, MINT)
    if pc > 0:
        heart(L, 850, 790 - int(8 * math.sin(TA * 5)), int(80 * pc), MINT)
    return L
def s7(L):
    bg = DG
    headline(bg, WHITE, ["Wie startest du", "in schwierige", "Elterngespräche?"], 190, 74, [0.0, 0.7, 1.4], lh=90)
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
PATH = {2: [(4.9, 1.0, 540, 675), (5.8, 2.2, 560, 840), (6.8, 2.2, 560, 840), (7.5, 1.0, 540, 675)]}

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
        pts = {1: [0.0, 1.5, 3.0], 2: [3.6, 5.5, 6.0, 6.6, 7.2], 3: [1.0, 4.4, 5.0], 4: [3.5, 5.2, 6.4], 5: [2.0, 4.5, 6.8], 6: [1.0, 4.0, 5.5], 7: [0.5, 3.8]}
        for i, tl in pts.items():
            for t in tl: cv2.imwrite(f"stills/s{i}_{t}.png", cv2.cvtColor(frame(i, t), cv2.COLOR_RGB2BGR))
    else:
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS),
            "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "stumm.mp4"], stdin=subprocess.PIPE)
        for i in range(1, 8):
            for f in range(int(FPS * DUR[i - 1])):
                proc.stdin.write(frame(i, (f / FPS - A0) * K).tobytes())
        proc.stdin.close(); proc.wait(); print("fertig", sum(DUR))
