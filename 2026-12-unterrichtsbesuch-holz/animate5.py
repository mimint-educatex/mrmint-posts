import sys, math, cv2, numpy as np, subprocess
sys.path.insert(0, "/home/claude/mrmint-posts/tools")
from mrmint_mint2 import BODY, HEAD
from PIL import Image, ImageDraw
W, H = 1080, 1350; FPS = 30; SEC = 5.0
DG = (16, 72, 57); WHITE = (255, 255, 255); MINT = (44, 168, 158); INK = (18, 26, 24)
GREYL = (205, 212, 210); WOOD = (201, 156, 104); WOODD = (150, 104, 60); DOWEL = (226, 190, 140); METAL = (92, 100, 98)
dark = {1, 7}
AA = cv2.LINE_AA
def load(p): return cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2RGB)
def ease(t): t = min(max(t, 0), 1); return 1 - (1 - t) ** 3
def lerp(a, b, t): return a + (b - a) * t
def blend(c, f): return tuple(int(c[i] * (1 - f) + 255 * f) for i in range(3))

def bands(img, bg):
    diff = np.abs(img.astype(int) - np.array(bg)).sum(2) > 30
    rows = diff.any(1); out = []; y = 130
    while y < H - 110:
        if rows[y]:
            s = y
            while y < H - 110 and rows[y:y + 14].any(): y += 1
            out.append((s, y))
        y += 1
    return out

def text(L, items):
    im = Image.fromarray(L); d = ImageDraw.Draw(im)
    for (x, y, s, font, col, anchor) in items: d.text((x, y), s, font=font, fill=col, anchor=anchor)
    return np.array(im)

def rotpoly(L, pts, a, px, py, col):
    c, s = math.cos(a), math.sin(a)
    q = [(px + x * c - y * s, py + x * s + y * c) for x, y in pts]
    cv2.fillPoly(L, [np.array(q, np.int32)], col, AA)

# ---------- Szene 3: Hammer, Dübel, Uhr ----------
def scene3(L, ts):
    ts = min(ts, 2.8); per = 0.4; n = int(ts / per + 1e-6); p = (ts / per) - n
    ytop = 770 + 14 * (n + ease(p / 0.15))
    prog = min(ts / 2.8, 1)
    cv2.rectangle(L, (520, int(ytop)), (560, 1000), DOWEL, -1, AA)
    cv2.line(L, (520, int(ytop)), (520, 930), blend(DOWEL, -0.2) if False else (196, 160, 110), 2, AA)
    cv2.rectangle(L, (150, 930), (930, 1100), WOOD, -1, AA)
    for k, yy in enumerate((962, 996, 1030, 1066)):
        cv2.line(L, (150 + 20 * k, yy), (930 - 30 * k, yy + (3 if k % 2 else -3)), WOODD, 2, AA)
    cv2.rectangle(L, (150, 930), (930, 1100), INK, 3, AA)
    a = math.radians(40 * math.sin(math.pi * p / 0.75)) if p < 0.75 else 0.0
    px, py = 770, ytop - 32
    rotpoly(L, [(-175, -9), (40, -9), (40, 9), (-175, 9)], a, px, py, (140, 98, 58))
    rotpoly(L, [(-285, -32), (-175, -32), (-175, 32), (-285, 32)], a, px, py, METAL)
    cx, cy, r = 900, 655, 70
    cv2.circle(L, (cx, cy), r, GREYL, 14, AA)
    if prog > 0: cv2.ellipse(L, (cx, cy), (r, r), -90, 0, 360 * prog, MINT, 14, AA)
    return text(L, [(cx, cy - 8, f"{int(60 * prog)}", HEAD(46), INK, "mm"), (cx, cy + 32, "MIN", BODY(20, "SemiBold"), (96, 106, 103), "mm"),
                    (cx, cy - r - 34, "DÜBEL-GRUPPE", BODY(22, "SemiBold"), MINT, "mm")])

# ---------- Szene 4: Rotation, dann Experten ----------
SX = [200, 420, 640, 860]; SY = 720
COLS = [MINT, DG, INK, (150, 160, 157)]
def scene4(L, ts):
    fade = ease((ts - 2.0) / 0.5)
    if fade < 1:
        for x in SX: cv2.rectangle(L, (x - 55, SY - 55), (x + 55, SY + 55), blend(MINT, fade), 3, AA)
    rot = ease((ts - 0.8) / 0.8); go = ease((ts - 2.1) / 0.9)
    tx = [(540, 880), (300, 1040), (540, 1040), (780, 1040)]
    pos = []
    for j in range(4):
        a, b = SX[j], SX[(j + 1) % 4]
        x = lerp(a, b, rot); y = SY + (110 * math.sin(math.pi * rot) if j == 3 else 0)
        x = lerp(x, tx[j if j == 0 else j][0] if False else tx[[1, 2, 3, 0][j] if False else 0][0], 0) if False else x
        pos.append((x, y))
    order = [1, 2, 3, 0]   # Dot j steht nach der Rotation an Station (j+1)%4; Ziele: Dot 1 wird Vortragender
    targets = {1: tx[0], 2: tx[1], 3: tx[2], 0: tx[3]}
    for j in range(4):
        x, y = pos[j]; tgt = targets[j]
        x = lerp(x, tgt[0], go); y = lerp(y, tgt[1], go)
        r = 26 + (16 if j == 1 else 0) * go
        if j == 1 and ts > 3.0:
            for k in range(3):
                q = ((ts * 70 + k * 40) % 120); cv2.circle(L, (int(x), int(y)), int(r + q), blend(MINT, q / 120), 3, AA)
        cv2.circle(L, (int(x), int(y)), int(r), COLS[j], -1, AA)
    lab = "GEPLANT: ALLE ROTIEREN DURCH ALLE STATIONEN" if ts < 1.9 else "SPONTAN: GRUPPEN STELLEN IHRE STATION VOR"
    return text(L, [(M0, 580, lab, BODY(24, "SemiBold"), MINT, "la")])
M0 = 80

# ---------- Szene 5: Weg um das Hindernis ----------
def build_path():
    pts = [(x, 990) for x in range(160, 431, 2)]
    for k in range(0, 181, 3):
        ang = math.radians(180 + k); pts.append((540 + 110 * math.cos(ang), 990 + 110 * math.sin(ang)))
    pts += [(x, 990) for x in range(650, 901, 2)]
    cum = [0]
    for i in range(1, len(pts)): cum.append(cum[-1] + math.dist(pts[i], pts[i - 1]))
    return pts, cum
PTS, CUM = build_path()
def scene5(L, ts):
    for x in range(160, 900, 24): cv2.line(L, (x, 990), (x + 12, 990), (190, 196, 194), 3, AA)
    cv2.rectangle(L, (480, 930), (600, 1050), WOOD, -1, AA); cv2.rectangle(L, (480, 930), (600, 1050), INK, 3, AA)
    cv2.line(L, (480, 975), (600, 975), WOODD, 2, AA); cv2.line(L, (480, 1010), (600, 1010), WOODD, 2, AA)
    seg1 = CUM[135]; total = CUM[-1]
    if ts < 0.9: d = seg1 * ease(ts / 0.9)
    elif ts < 1.4: d = seg1
    else: d = seg1 + (total - seg1) * ease((ts - 1.4) / 1.5)
    idx = max(i for i in range(len(CUM)) if CUM[i] <= d)
    tr = np.array(PTS[:idx + 1] + [(PTS[idx])], np.int32)
    if len(tr) > 1: cv2.polylines(L, [tr], False, MINT, 8, AA)
    px, py = PTS[idx]
    wob = 4 * math.sin(ts * 40) if 0.9 <= ts < 1.4 else 0
    arrived = d >= total - 1
    cv2.circle(L, (900, 990), 30, MINT if arrived else (255, 255, 255), -1, AA); cv2.circle(L, (900, 990), 30, INK, 3, AA)
    if arrived:
        q = ((ts - 2.9) * 90) % 70
        cv2.circle(L, (900, 990), int(30 + q), blend(MINT, q / 70), 3, AA)
    cv2.circle(L, (int(px + wob), int(py)), 18, DG, -1, AA)
    return text(L, [(160, 930, "PLAN", BODY(22, "SemiBold"), (130, 140, 137), "mm"), (900, 930, "ZIEL", BODY(22, "SemiBold"), MINT, "mm"),
                    (540, 1090, "WEG GEÄNDERT, ZIEL GEHALTEN", BODY(22, "SemiBold"), MINT, "mm") if ts > 3.0 else (0, 0, "", BODY(2), WHITE, "mm")])

SCENES = {3: (scene3, 1.2), 4: (scene4, 1.0), 5: (scene5, 1.1)}

from words import chunks
from mrmint_mint2 import HEAD
AUD = [7.549, 7.706, 18.051, 6.922, 5.251, 17.241, 3.709]
A0 = 0.4; TAIL = 0.9
K = 1.08
DUR = [A0 + a / K + TAIL for a in AUD]
ANCH = {3: [0.2, 1.9, 5.0, 8.0], 4: [0.2, 2.5, 3.4], 5: [0.0, 0.7, 2.2, 3.0, 4.4],
        6: [0.0, 0.6, 2.2, 3.0, 7.5, 8.3, 12.0, 12.9], 7: [0.0, 0.6, 1.9, 2.9]}
RED = (200, 70, 60); PAPER = (246, 248, 247)
SLIDE_Y = 170; CAPY = 1345; SH = 1090

def fade_col(col, bg, p): return tuple(int(bg[i] + (col[i] - bg[i]) * p) for i in range(3))
def head_lines(L, bg, col, lines, x, ys, size, ta, starts):
    items = []
    for s, y, t0 in zip(lines, ys, starts):
        p = ease((ta - t0) / 0.4)
        if p > 0: items.append((x, y + int((1 - p) * 22), s, HEAD(size), fade_col(col, bg, p), "la"))
    return text(L, items) if items else L

# ---------- Folie 1 ----------
def slide1(base, ta):
    L = base.copy(); bg = DG
    L = head_lines(L, bg, WHITE, ["Dein Plan kippt", "mitten im Besuch?"], 80, [270, 376], 92, ta, [0.0, 0.5])
    if ta > 1.0:
        w = int(130 * ease((ta - 1.0) / 0.4)); cv2.rectangle(L, (80, 505), (80 + w, 513), MINT, -1)
    g = ease((ta - 0.4) / 0.6)
    if g <= 0: return L
    sh = 0.0
    if 2.5 < ta < 3.6: sh = 7 * math.sin(ta * 55) * (1 - (ta - 2.5) / 1.1)
    ox, oy = int(sh), int((1 - g) * 40)
    lay = L.copy()
    x0, x1, y0, y1 = 110 + ox, 970 + ox, 590 + oy, 1100 + oy
    cv2.rectangle(lay, (x0 + 10, y0 + 12), (x1 + 10, y1 + 12), (8, 50, 40), -1, AA)
    cv2.rectangle(lay, (x0, y0), (x1, y1), PAPER, -1, AA)
    cv2.rectangle(lay, (x0, y0), (x1, y1), INK, 3, AA)
    ix0, iw = x0 + 50, 760
    items = [(ix0, y0 + 40, "UNTERRICHTSENTWURF", BODY(24, "SemiBold"), MINT, "la"), (x1 - 50, y0 + 40, "60 Minuten", BODY(24, "SemiBold"), (110, 118, 116), "ra")]
    ty = y0 + 130; th = 70
    seg = [("Einstieg", 10, MINT), ("Erarbeitung", 40, DG), ("Sicherung", 10, MINT)]
    unit = iw / 60.0
    grow = ease((ta - 1.0) / 1.3)
    over = ease((ta - 2.6) / 0.6)
    fixp = ease((ta - 4.2) / 0.5)
    sx = ix0; wob = 0
    for k, (lab, mins, col) in enumerate(seg):
        wseg = mins * unit
        if k == 1: wseg += 320 * over
        a = sx; b = sx + wseg
        if k == 1 and over > 0: col = fade_col(RED, DG, over)
        if k == 2 and over > 0: col = fade_col(RED, MINT, over)
        vis = min(grow * iw - (a - ix0), wseg) if over == 0 else wseg
        if vis > 2:
            cv2.rectangle(lay, (int(a), ty), (int(a + vis), ty + th), col, -1, AA)
            cv2.rectangle(lay, (int(a), ty), (int(a + vis), ty + th), INK, 3, AA)
            if vis > wseg - 1: items.append(((a + min(b, x1 - 20)) / 2 if k != 1 else (a + (a + mins * unit)) / 2, ty + th + 14, lab, BODY(22, "SemiBold"), (96, 106, 103), "ma"))
        sx = b
    if over > 0.5: items.append((ix0 + 330, ty - 34, "+ 15 Minuten", BODY(30, "SemiBold"), RED, "mm"))
    # Strich durch den alten Plan
    if fixp > 0: cv2.line(lay, (ix0 - 12, ty + th // 2), (int(ix0 - 12 + (iw + 24) * fixp), ty + th // 2), RED, 7, AA)
    # neuer Plan
    ny = ty + 250
    if ta > 4.5:
        items.append((ix0, ny - 52, "NEUER PLAN", BODY(24, "SemiBold"), MINT, "la"))
        ng = ease((ta - 4.6) / 1.0); xx = ix0
        for wm, col in ((95, MINT), (330, DG), (180, MINT), (155, (150, 160, 157))):
            vis = min(ng * iw - (xx - ix0), wm)
            if vis > 2:
                cv2.rectangle(lay, (int(xx), ny), (int(xx + vis), ny + th), col, -1, AA); cv2.rectangle(lay, (int(xx), ny), (int(xx + vis), ny + th), INK, 3, AA)
            xx += wm
        ck = ease((ta - 5.6) / 0.4)
        if ck > 0:
            cx, cy = x1 - 60, ny - 58
            cv2.circle(lay, (cx, cy), int(34 * ck), MINT, -1, AA)
            cv2.polylines(lay, [np.array([(cx - 14, cy), (cx - 4, cy + 11), (cx + 15, cy - 11)], np.int32)], False, WHITE, 6, AA)
    lay = text(lay, items)
    return cv2.addWeighted(lay, g, L, 1 - g, 0)

# ---------- Folie 2 ----------
TB = [(300, 650), (780, 650), (300, 940), (780, 940)]    # Tisch-Mitten
CW = [0, 1, 3, 2]                                       # im Uhrzeigersinn
NAMES = ["Schrauben", "Nageln", "Leimen", "Dübeln"]
def icon(L, k, x, y):
    if k == 0:
        cv2.circle(L, (x, y), 24, METAL, -1, AA); cv2.circle(L, (x, y), 24, INK, 3, AA)
        cv2.line(L, (x - 13, y - 13), (x + 13, y + 13), INK, 5, AA)
    elif k == 1:
        cv2.line(L, (x, y - 24), (x, y + 28), METAL, 6, AA); cv2.rectangle(L, (x - 16, y - 30), (x + 16, y - 22), INK, -1, AA)
    elif k == 2:
        cv2.rectangle(L, (x - 16, y - 8), (x + 16, y + 28), MINT, -1, AA); cv2.rectangle(L, (x - 16, y - 8), (x + 16, y + 28), INK, 3, AA)
        cv2.fillPoly(L, [np.array([(x - 7, y - 8), (x + 7, y - 8), (x + 3, y - 26), (x - 3, y - 26)])], WHITE, AA)
        cv2.polylines(L, [np.array([(x - 7, y - 8), (x + 7, y - 8), (x + 3, y - 26), (x - 3, y - 26)])], True, INK, 3, AA)
    else:
        cv2.rectangle(L, (x - 26, y - 11), (x + 26, y + 11), DOWEL, -1, AA); cv2.rectangle(L, (x - 26, y - 11), (x + 26, y + 11), INK, 3, AA)
        for dx in (-12, 0, 12): cv2.line(L, (x + dx, y - 11), (x + dx, y + 11), WOODD, 2, AA)
def slide2(base, ta):
    L = base.copy(); bg = WHITE
    L = head_lines(L, bg, INK, ["Technik,", "Holzverbindungen"], 80, [218, 306], 76, ta, [1.1, 2.4])
    items = []
    if ta > 3.8: 
        p = ease((ta - 3.8) / 0.4)
        if p > 0: items.append((80, 440, "4 STATIONEN", BODY(24, "SemiBold"), fade_col(MINT, bg, p), "la"))
    for k, (cx, cy) in enumerate(TB):
        p = ease((ta - 3.9 - 0.2 * k) / 0.4)
        if p <= 0: continue
        hw, hh = int(165 * p), int(85 * p)
        cv2.rectangle(L, (cx - hw, cy - hh), (cx + hw, cy + hh), WOOD, -1, AA)
        for yy in (-45, -10, 25, 58):
            if p > 0.9: cv2.line(L, (cx - 150, cy + yy), (cx + 150, cy + yy + 2), WOODD, 2, AA)
        cv2.rectangle(L, (cx - hw, cy - hh), (cx + hw, cy + hh), INK, 3, AA)
        sp = ease((ta - 5.3 - 0.3 * k) / 0.4)
        if sp > 0:
            cv2.rectangle(L, (cx - 150, cy - 62), (cx + 150, cy + 62), WOOD, -1, AA)
            cv2.rectangle(L, (cx - 150, cy - 62), (cx + 150, cy + 62), INK, 3, AA)
            icon(L, k, cx - 98, cy)
            items.append((cx - 52, cy, NAMES[k], BODY(36, "Bold"), fade_col(INK, WOOD, sp), "lm"))
    # Gruppen
    rot = ease((ta - 6.5) / 1.1)
    gcols = [MINT, DG, INK, (150, 160, 157)]
    for g in range(4):
        pa = TB[CW[g]]; pb = TB[CW[(g + 1) % 4]]
        gp = ease((ta - 4.3 - 0.15 * g) / 0.4)
        if gp <= 0: continue
        cx = lerp(pa[0], pb[0], rot); cy = lerp(pa[1], pb[1], rot) - 120
        for dx in (-38, 0, 38): cv2.circle(L, (int(cx + dx), int(cy)), int(17 * gp), gcols[g], -1, AA)
    return text(L, items)


def minimap(L, ta):
    g = ease((ta - 14.3) / 0.5)
    if g <= 0: return L
    lay = L.copy(); items = []
    xs_ = [150, 310, 470, 630]; y = 575
    nm = ["Schrauben", "Nageln", "Leimen", "Dübeln"]
    for k, x in enumerate(xs_):
        hot = (k == 3) and ta > 15.0
        cv2.rectangle(lay, (x - 60, y - 28), (x + 60, y + 28), WOOD, -1, AA)
        cv2.rectangle(lay, (x - 60, y - 28), (x + 60, y + 28), MINT if hot else INK, 6 if hot else 3, AA)
        items.append((x, y + 48, nm[k], BODY(20, "SemiBold"), MINT if hot else (96, 106, 103), "mm"))
        step = 0.0
        if k < 3 and ta > 15.6:
            q = (ta - 15.6) / 1.2
            step = 0.45 * math.sin(math.pi * min(q, 1.0)) if q < 1.0 else 0.0
        dx = step * 160
        for j in (-28, 0, 28):
            cv2.circle(lay, (int(x + j + dx), y - 52), 12, (150, 160, 157) if k < 3 else MINT, -1, AA)
    if ta > 16.8:
        items.append((390, y + 84, "ROTATION STEHT", BODY(26, "SemiBold"), RED, "mm"))
        cv2.line(lay, (545, y - 20), (585, y + 20), RED, 5, AA); cv2.line(lay, (585, y - 20), (545, y + 20), RED, 5, AA)
    lay = text(lay, items)
    return cv2.addWeighted(lay, g, L, 1 - g, 0)

# ---------- Untertitel ----------
SUBS = {i: chunks(i) for i in range(1, 8)}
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

sc = SH / H; tw = int(W * sc)
proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS),
    "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "stumm4.mp4"], stdin=subprocess.PIPE)
for i in range(1, 8):
    full = load(f"post_scene/holz_{i}.png"); base = load(f"post_scene_base/holz_{i}.png")
    bg = DG if i in dark else WHITE
    blank = np.empty_like(full); blank[:] = bg
    blank[:130] = full[:130]; blank[H - 215:, :400] = full[H - 215:, :400]; blank[H - 110:, W - 400:] = full[H - 110:, W - 400:]
    if i > 2:
        masked = base.copy(); masked[H - 215:, :400] = bg; masked[H - 110:, W - 400:] = bg
        bs = bands(masked, bg); anc = ANCH[i]; assert len(bs) == len(anc), (i, len(bs), len(anc))
        delta = np.abs(full.astype(int) - base.astype(int)).sum(2) > 0; ys, xs = np.where(delta)
    for f in range(int(FPS * DUR[i - 1])):
        t = f / FPS; ta = (t - A0) * K
        if i == 1: fr = slide1(blank, ta)
        elif i == 2: fr = slide2(blank, ta)
        else:
            fr = blank.copy()
            for k, (a, b) in enumerate(bs):
                p = ease((ta - anc[k]) / 0.4)
                if p <= 0: continue
                off = int((1 - p) * 24); n = fr[a + off:b + off].shape[0]
                fr[a + off:a + off + n] = cv2.addWeighted(base[a:b][:n], p, fr[a + off:a + off + n], 1 - p, 0)
            if len(xs):
                p = ease((ta - 5.4) / 0.8)
                if p > 0:
                    cut = int(xs.min() + (xs.max() - xs.min() + 1) * p); m = delta.copy(); m[:, cut:] = False; fr[m] = full[m]
                if ta > 6.3: fr = full.copy()
            if i == 3:
                if ta >= 1.9: fr = minimap(cv2.addWeighted(scene3(fr.copy(), max(0.0, min((ta - 4.3) / 13.1 * 2.8, 2.8))), ease((ta - 1.9) / 0.5), fr, 1 - ease((ta - 1.9) / 0.5), 0), ta)
            elif i == 4:
                if ta >= 0.2: fr = cv2.addWeighted(scene4(fr.copy(), max(0.0, (ta - 0.4) * 0.6)), ease((ta - 0.2) / 0.5), fr, 1 - ease((ta - 0.2) / 0.5), 0)
            elif i == 5:
                if ta >= 0.2: fr = cv2.addWeighted(scene5(fr.copy(), max(0.0, (ta - 0.3) * 0.75)), ease((ta - 0.2) / 0.5), fr, 1 - ease((ta - 0.2) / 0.5), 0)
        small = cv2.resize(fr, (tw, SH), interpolation=cv2.INTER_AREA)
        canvas = np.empty((1920, 1080, 3), np.uint8); canvas[:] = bg
        x = (1080 - tw) // 2; canvas[SLIDE_Y:SLIDE_Y + SH, x:x + tw] = small
        proc.stdin.write(caption(canvas, i, ta).tobytes())
proc.stdin.close(); proc.wait(); print("fertig")
