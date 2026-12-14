import sys, math, cv2, numpy as np, subprocess, os
sys.path.insert(0, "/home/claude/mrmint-posts/tools"); sys.path.insert(0, "/home/claude/test-holz/z1")
from mrmint_mint2 import BODY, HEAD
from PIL import Image, ImageDraw
from words_z1 import chunks
W, H = 1080, 1350; FPS = 30
DG = (16, 72, 57); WHITE = (255, 255, 255); MINT = (44, 168, 158); INK = (18, 26, 24)
GREY = (150, 160, 157); GREYL = (226, 231, 229); RED = (200, 70, 60); PAPER = (246, 248, 247)
AA = cv2.LINE_AA
AUD = [6.609, 7.001, 8.751, 12.748, 3.631, 7.549, 7.314, 5.250612]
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

# ---- Folie 1
def s1(L):
    bg = DG
    headline(bg, WHITE, ["Dieses Wort im Ziel", "schadet dir in der", "Lehrprobe."], 190, 74, [0.1, 1.0, 1.9], lh=90)
    p = ease((TA - 2.0) / 0.5); cv2.rectangle(L, (80, 478), (80 + int(76 * p), 484), MINT, -1, AA)
    pc = ease((TA - 1.0) / 0.6)
    if pc > 0:
        oy = int((1 - pc) * 40)
        TXT.append((100, 640 + oy, "ZIEL IM ENTWURF", BODY(24, "SemiBold"), fade(MINT, bg, pc), "la"))
        rrect(L, 100, 690 + oy, 980, 950 + oy, 34, fill=fade(WHITE, bg, pc))
        f = HEAD(62); a, b, c = "Die Schüler ", "können", " …"
        wa, wb, wc = f.getlength(a), f.getlength(b), f.getlength(c); x0 = 540 - (wa + wb + wc) / 2; yc = 820 + oy
        hot = TA >= 6.0; dx = 6 * math.sin(TA * 38) * max(0, 1 - (TA - 6.0) / 1.0) if hot else 0
        col = fade(INK, WHITE, pc)
        TXT.append((x0, yc, a, f, col, "lm")); TXT.append((x0 + wa + dx, yc, b, f, RED if hot else col, "lm")); TXT.append((x0 + wa + wb, yc, c, f, col, "lm"))
        if hot:
            q = ease((TA - 6.2) / 0.4); cv2.line(L, (int(x0 + wa), yc + 44), (int(x0 + wa + wb * q), yc + 44), RED, 6, AA)
    return L
# ---- Folie 2
def s2(L):
    bg = WHITE
    headline(bg, INK, ["Dein Ziel steht", "schwarz auf weiß."], 190, 66, [0.0, 0.9], lh=82)
    ps = ease((TA - 0.5) / 0.6); oy = int((1 - ps) * 40)
    if ps > 0:
        rrect(L, 130 + 6, 440 + 6 + oy, 950 + 6, 1090 + 6 + oy, 16, fill=GREYL)
        rrect(L, 130, 440 + oy, 950, 1090 + oy, 16, fill=PAPER, line=INK, th=3)
        TXT.append((170, 480 + oy, "UNTERRICHTSENTWURF", BODY(24, "SemiBold"), fade(MINT, WHITE, ps), "la"))
        for y, w in [(550, 640), (590, 520), (760, 600), (800, 660), (840, 480), (880, 620)]:
            cv2.rectangle(L, (170, y + oy), (170 + w, y + 14 + oy), GREYL, -1, AA)
        TXT.append((170, 640 + oy, "ZIEL", BODY(22, "SemiBold"), MINT, "la"))
        TXT.append((170, 676 + oy, "Die Schüler können Brüche addieren.", BODY(33, "SemiBold"), INK, "la"))
        q = ease((TA - 1.84) / 1.0)
        if q > 0: cv2.line(L, (170, 722 + oy), (170 + int(600 * q), 722 + oy), RED, 6, AA)
    L = stamp(L, "GEPRÜFT", 740, 990, -12, RED, ease((TA - 4.0) / 0.35))
    q = ease((TA - 6.08) / 0.9)
    if q > 0:
        cv2.ellipse(L, (480, 692), (350, 52), 0, -20, -20 + 380 * q, RED, 6, AA)
    return L
# ---- Folie 3
def s3(L):
    bg = WHITE
    headline(bg, INK, ["Das musst du", "dann belegen."], 190, 66, [0.0, 0.7], lh=82)
    pc = ease((TA - 1.2) / 0.5)
    if pc > 0:
        rrect(L, 100, 440, 980, 540, 24, fill=PAPER, line=INK, th=3)
        TXT.append((140, 490, "Die Schüler können Brüche addieren.", BODY(33, "SemiBold"), fade(INK, PAPER, pc), "lm"))
    dots = [(215 + c * 130, 650 + r * 125) for r in range(4) for c in range(6)]
    for k, (x, y) in enumerate(dots):
        p = ease((TA - 3.4 - k * 0.04) / 0.3)
        if p <= 0: continue
        good = k % 3 == 0 and k < 22   # 8 Haken
        t_chk = 4.9 + (k // 3) * 0.17
        t_q = 6.6 + k * 0.055
        r = int(34 * p)
        if good and TA >= t_chk:
            cv2.circle(L, (x, y), r, MINT, -1, AA); check(L, x, y, 36, WHITE, 6, ease((TA - t_chk) / 0.25))
        elif (not good) and TA >= t_q:
            cv2.circle(L, (x, y), r, (255, 255, 255), -1, AA); cv2.circle(L, (x, y), r, RED, 5, AA)
            TXT.append((x, y + 1, "?", HEAD(40), RED, "mm"))
        else:
            cv2.circle(L, (x, y), r, GREYL, -1, AA); cv2.circle(L, (x, y), r, GREY, 3, AA)
    return L
# ---- Folie 4
def s4(L):
    bg = WHITE
    headline(bg, INK, ["Schreib, was sie tun."], 190, 66, [0.0])
    rrect(L, 100, 400, 980, 500, 24, fill=PAPER, line=GREY, th=3)
    TXT.append((140, 450, "Die Schüler können Brüche addieren", BODY(32, "Medium"), GREY, "lm"))
    q = ease((TA - 0.5) / 0.6)
    if q > 0: cv2.line(L, (140, 452), (140 + int(690 * q), 452), RED, 6, AA)
    pb = ease((TA - 3.84) / 0.5)
    if pb > 0:
        oy = int((1 - pb) * 30)
        rrect(L, 100, 580 + oy, 980, 1020 + oy, 30, fill=WHITE, line=MINT, th=5)
        TXT.append((140, 630 + oy, "Die Schüler …", HEAD(46), fade(INK, WHITE, pb), "la"))
        if TA > 5.0: cv2.rectangle(L, (140, 744), (156, 760), MINT, -1, AA)
        if TA > 9.0: cv2.rectangle(L, (140, 884), (156, 900), MINT, -1, AA)
        reveal(L, ["addieren Brüche mit", "gleichnamigen Nennern"], 180, 730, 36, INK, (TA - 5.6) / 2.4, WHITE)
        reveal(L, ["bearbeiten einfache", "anwendungsorientierte Aufgaben"], 180, 870, 36, INK, (TA - 9.36) / 3.5, WHITE)
    return L
# ---- Folie 5
def s5(L):
    bg = WHITE
    headline(bg, INK, ["Das kannst du sehen."], 190, 66, [0.0])
    segs = [(90, 290, "Einstieg"), (290, 690, "Erarbeitung"), (690, 990, "Sicherung")]
    pb = ease((TA - 0.1) / 0.5)
    mint_p = ease((TA - 2.16) / 0.5)
    for k, (a, b, lab) in enumerate(segs):
        fill = fade(MINT, GREYL, mint_p) if k == 2 else GREYL
        cv2.rectangle(L, (a, 690), (b, 810), fill, -1, AA); cv2.rectangle(L, (a, 690), (b, 810), INK, 3, AA)
        TXT.append(((a + b) // 2, 750, lab, BODY(28, "SemiBold"), fade(WHITE, INK, mint_p) if k == 2 else INK, "mm"))
    pe = ease((TA - 0.3) / 0.4)
    if pe > 0:
        cx, cy = 490, 560
        cv2.ellipse(L, (cx, cy), (70, 40), 0, 0, 360, fade(INK, WHITE, pe), 5, AA)
        cv2.circle(L, (cx + int(10 * math.sin(TA * 3)), cy), 18, fade(MINT, WHITE, pe), -1, AA)
    pc = ease((TA - 2.9) / 0.4)
    if pc > 0:
        cx, cy = 840, 560; cv2.circle(L, (cx, cy), int(46 * pc), MINT, -1, AA); check(L, cx, cy, 52, WHITE, 8, ease((TA - 2.9) / 0.4))
        TXT.append((840, 880, "Ziel sichtbar", BODY(32, "SemiBold"), fade(MINT, WHITE, ease((TA - 3.0) / 0.4)), "mm"))
    return L
# ---- Folie 6
BX = [121 + k * 106 for k in range(8)]
def s6(L):
    bg = WHITE
    headline(bg, INK, ["Stunde, nicht Einheit."], 190, 66, [0.0])
    pb = ease((TA - 0.3) / 0.5)
    TXT.append((121, 630, "EINHEIT: BRUCHRECHNUNG", BODY(26, "SemiBold"), fade(MINT, WHITE, pb), "la"))
    A = ease((TA - 1.76) / 0.4); B = ease((TA - 3.04) / 0.5)
    for k, x in enumerate(BX):
        if pb <= 0: break
        fill = GREYL; PINK = (232, 170, 160)
        if k == 3: fill = fade(PINK, GREYL, A) if B == 0 else fade(MINT, fade(PINK, GREYL, A), B)
        elif A > 0: fill = fade(PINK, GREYL, A * (1 - B))
        th = 3
        if k == 3 and TA > 6.1: th = 4 + int(5 * abs(math.sin((TA - 6.1) * 4)))
        cv2.rectangle(L, (x, 690), (x + 96, 810), fill, -1, AA); cv2.rectangle(L, (x, 690), (x + 96, 810), INK, th, AA)
    if A > 0:
        xl = lerp(BX[0], BX[3], B); xr = lerp(BX[7] + 96, BX[3] + 96, B); col = fade(RED, MINT, 1 - B) if False else (MINT if B > 0.5 else RED)
        cv2.line(L, (int(xl), 850), (int(xr), 850), col, 5, AA); cv2.line(L, (int(xl), 830), (int(xl), 850), col, 5, AA); cv2.line(L, (int(xr), 830), (int(xr), 850), col, 5, AA)
        TXT.append(((xl + xr) / 2, 910, "STUNDENZIEL" if B > 0.5 else "EINHEITSZIEL", BODY(32, "SemiBold"), col, "mm"))
    pc = ease((TA - 6.56) / 0.4)
    if pc > 0:
        cx, cy = BX[3] + 48, 580; cv2.circle(L, (cx, cy), int(40 * pc), MINT, -1, AA); check(L, cx, cy, 46, WHITE, 7, ease((TA - 6.56) / 0.4))
    return L
# ---- Folie 7
def s7(L):
    bg = WHITE
    headline(bg, INK, ["Frag deine", "Seminarleitung."], 190, 66, [0.0, 0.5], lh=82)
    pn = ease((TA - 0.4) / 0.6); oy = int((1 - pn) * 40)
    if pn > 0:
        rrect(L, 90 + 6, 480 + 6 + oy, 500 + 6, 960 + 6 + oy, 16, fill=GREYL)
        rrect(L, 90, 480 + oy, 500, 960 + oy, 16, fill=PAPER, line=INK, th=3)
        TXT.append((125, 520 + oy, "SEMINAR", BODY(26, "SemiBold"), MINT, "la"))
        for y, w in [(590, 300), (630, 220), (800, 280), (840, 200)]:
            cv2.rectangle(L, (125, y + oy), (125 + w, y + 12 + oy), GREYL, -1, AA)
        TXT.append((125, 700 + oy, "Formulierung", BODY(32, "SemiBold"), INK, "la"))
        TXT.append((125, 744 + oy, "der Ziele", BODY(32, "SemiBold"), INK, "la"))
        pc = ease((TA - 4.24) / 0.5)
        if pc > 0: check(L, 400, 740 + oy, 70, MINT, 10, pc)
    cards = [("MATHE", "Die SuS addieren …", 5.2), ("DEUTSCH", "Die SuS erschließen …", 5.76), ("TECHNIK", "Die SuS fertigen an …", 6.24)]
    for k, (lab, s, t0) in enumerate(cards):
        p = ease((TA - t0) / 0.4)
        if p <= 0: continue
        y = 480 + k * 165 + int((1 - p) * 30)
        rrect(L, 560, y, 990, y + 135, 24, fill=WHITE, line=fade(MINT, WHITE, p), th=4)
        TXT.append((590, y + 28, lab, BODY(22, "SemiBold"), fade(MINT, WHITE, p), "la"))
        TXT.append((590, y + 78, s, BODY(31, "Medium"), fade(INK, WHITE, p), "la"))
    return L
# ---- Folie 8
def s8(L):
    bg = DG
    headline(bg, WHITE, ["Welches Wort hat dir", "im Referendariat", "Ärger gemacht?"], 190, 74, [0.0, 1.0, 2.4], lh=90)
    p = ease((TA - 3.4) / 0.5)
    if p > 0:
        oy = int((1 - p) * 40); col = fade(WHITE, bg, p)
        rrect(L, 160, 700 + oy, 920, 960 + oy, 44, fill=None, line=col, th=6)
        cv2.fillPoly(L, [np.array([(250, 958 + oy), (330, 958 + oy), (230, 1030 + oy)], np.int32)], bg, AA)
        cv2.polylines(L, [np.array([(250, 960 + oy), (230, 1030 + oy), (330, 960 + oy)], np.int32)], False, col, 6, AA)
        for k in range(3):
            a = 0.35 + 0.65 * (math.sin(TA * 5 - k * 0.9) * 0.5 + 0.5)
            cv2.circle(L, (440 + k * 100, 830 + oy), 20, fade(MINT, bg, a * p), -1, AA)
    return L

SCENES = {1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8}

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
    sc = SH / H; tw = int(W * sc); bg = DG if i in dark else WHITE
    small = cv2.resize(L, (tw, SH), interpolation=cv2.INTER_AREA)
    canvas = np.empty((1920, 1080, 3), np.uint8); canvas[:] = bg
    x = (1080 - tw) // 2; canvas[SLIDE_Y:SLIDE_Y + SH, x:x + tw] = small
    return caption(canvas, i, ta)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        os.makedirs("stills", exist_ok=True)
        pts = {1: [1.5, 6.4], 2: [2.5, 7.0], 3: [5.8, 8.4], 4: [1.5, 12.0], 5: [3.4], 6: [2.2, 5.0, 7.5], 7: [6.8], 8: [3.8]}
        for i, tl in pts.items():
            for t in tl: cv2.imwrite(f"stills/s{i}_{t}.png", cv2.cvtColor(frame(i, t), cv2.COLOR_RGB2BGR))
    else:
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS),
            "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "stumm.mp4"], stdin=subprocess.PIPE)
        for i in range(1, 9):
            for f in range(int(FPS * DUR[i - 1])):
                proc.stdin.write(frame(i, (f / FPS - A0) * K).tobytes())
        proc.stdin.close(); proc.wait(); print("fertig", sum(DUR))
