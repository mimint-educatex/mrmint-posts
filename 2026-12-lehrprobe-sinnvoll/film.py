# Lehrprobe, Fassung 3: eine Geschichte von der Nacht vor der Lehrprobe bis zum Alltag danach. Bauen: python3 film.py
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "reel_stimme"))
from basis import *
lade()
def f1(L):
    ta = zeit(); titel("Bis zu 20 Stunden", "Vorbereitung für", "1 Unterrichtsstunde.", (106, 92, 100))
    # Fenster: Tag und Nacht wechseln, waehrend die Uhr rast
    u = 0.72 + 0.83 * min(max(ta + 0.1, 0) / 2.4, 1) + 0.012 * max(ta - 2.3, 0); hell = 0.5 + 0.5 * math.cos(u * 2 * math.pi + math.pi); himmel = fade((150, 205, 230), (24, 34, 66), hell)
    rrect(L, 70, 530, 440, 840, 14, fill=himmel, line=WHITE, th=12)
    M = L[536:834, 76:434]; ph = u % 1.0
    for k, col, r in ((0.0, (245, 240, 215), 44), (0.5, GOLD, 52)):
        q = (ph + k + 0.25) % 1.0; cx = int(lerp(-120, 480, q * 2)) if q < 0.5 else -300; cy = int(190 - 130 * math.sin(math.pi * min(q * 2, 1)))
        cv2.circle(M, (cx, cy), r, col, -1, AA)
        if k == 0.0 and q < 0.5: cv2.circle(M, (cx + 20, cy - 12), 38, tuple(int(v) for v in himmel), -1, AA)
    cv2.line(L, (255, 536), (255, 834), WHITE, 8, AA); cv2.line(L, (76, 685), (434, 685), WHITE, 8, AA)
    std = int(min(max(3 + (ta + 0.1) / 2.3 * 17, 3), 20)); q = ease((ta - T(1, "für")) / 0.3)
    cv2.circle(L, (815, 640), 142, GOLD, -1, AA); cv2.circle(L, (815, 640), 142, WHITE, 8, AA)
    lab(815, 612, f"{std}", 150, DG, 1, GOLD); lab(815, 712, "Stunden", 48, DG, 1, GOLD)
    gesicht(L, 560, 1000 + int(18 * min(max(ta, 0) / 3, 1) + (9 * math.sin((ta - 3) * 3.4) if ta > 3 else 0)), 170, MINT, "neutral" if ta < 1.0 else "muede")
    tisch(L, 40, 1040, 1078)
    n = 3 + int(max(ta, 0) / 0.2)
    for k in range(min(n, 18)):
        x = 235 + (k * 37 % 17) - 8; blatt(L, x, 1062 - k * 11, 230, 16, (k * 53 % 7) - 3, 0, WHITE)
    # das eine fertige Blatt
    p = an(T(1, "eine") - 0.1, 0.3)
    s = 1 + 0.1 * math.sin(math.pi * p) if p < 1 else 1
    if p > 0.02: blatt(L, 865, int(960 + (1 - p) * 60), 190 * s * p, 230 * s * p, 5, 5, HELLGOLD); lab(865, 878, "", 40)
    return L
def f2(L):
    ta = zeit(); tafel(L, "Sogar die Kästchen!", 92); tk, tm, ta2 = T(2, "Kästchen"), T(2, "millimeter"), T(2, "ausgerichtet")
    rrect(L, 92, 352, 852, 1124, 14, fill=(190, 215, 207)); rrect(L, 78, 340, 838, 1112, 14, fill=PAPER, line=INK, th=7)
    lab(458, 398, "Arbeitsblatt", 60, DG, 1, PAPER); cv2.line(L, (130, 442), (786, 442), GREYL, 5, AA)
    q = ease((ta - tm) / 0.75); fix = ease((ta - ta2) / 0.3)
    ab = ((0, 0, 0), (34, 10, 8), (-22, -8, -6), (26, 6, 5))
    for k, (dx, dy, w) in enumerate(ab):
        y = 535 + k * 145; m = ease((ta - tm - 0.2 * k + 0.1) / 0.3); f = 1 - m; hüpf = 0
        rpoly(L, 205 + dx * f, y + dy * f, 92, 92, w * f, HELLGOLD if m > 0.9 or k == 0 else WHITE, INK, 7)
        if k == 0 or m > 0.9: check(L, 203, y + 2, 56, MINT, 12, 1.0 if k == 0 else ease((ta - tm - 0.2 * k - 0.2) / 0.2))
        for j in range(2): cv2.line(L, (300, y - 20 + j * 42), (760 - j * 130 - k * 25, y - 20 + j * 42), GREY, 11, AA)
    if ta > tk - 0.1:  # Hilfslinie
        g = an(tk - 0.1, 0.35)
        for yy in range(470, int(470 + 560 * g), 30): cv2.line(L, (159, yy), (159, yy + 16), RED, 5, AA)
    # Lineal
    r = an(tk, 0.4); x = int(lerp(-130, 118, r)); rrect(L, x - 44, 462, x + 34, 1062, 6, fill=GOLD, line=INK, th=5)
    for k in range(28): cv2.line(L, (x + 34 - (34 if k % 5 == 0 else 20), 480 + k * 21), (x + 30, 480 + k * 21), INK, 4, AA)
    # Lehrkraft schaut genau hin
    gy = 1032 - int(4 * abs(math.sin(ta * 3))); gesicht(L, 925, gy, 150, MINT, "neutral" if ta < ta2 else "froh", -1)
    if ta < ta2 + 0.1:
        lx = int(lerp(700, 560, an(tk, 0.5)) + (25 if ta > tk else 120) * math.sin(ta * 4)); ly = int(560 + 420 * min(max((ta - tm) / 0.9, 0), 1)); cv2.circle(L, (lx, ly), 86, (235, 246, 250), -1, AA); cv2.line(L, (lx - 60, ly - 16), (lx + 58, ly - 16), GREY, 18, AA); cv2.line(L, (lx - 60, ly + 28), (lx + 20, ly + 28), GREY, 18, AA); lens(L, lx, ly, 86)
    pille(L, 250, 1024, 770, 1100, "auf 1 mm genau", 54, an(ta2, 0.25))
    return L
PLAN = ((1, 1, 0, 1, 1), (1, 0, 1, 1, 1), (0, 1, 1, 1, 0), (1, 1, 1, 0, 1), (1, 1, 0, 1, 0))
def f3(L):
    ta = zeit(); tafel(L, "Und im Alltag?", 92); tn, te = T(3, "nicht"), T(3, "niemand")
    rrect(L, 92, 352, 1012, 868, 20, fill=(190, 215, 207)); rrect(L, 78, 340, 998, 856, 20, fill=WHITE, line=INK, th=7)
    for d, s in enumerate(("Mo", "Di", "Mi", "Do", "Fr")):
        x = 170 + d * 184; lab(x, 390, s, 54, DG)
        for h in range(5):
            y = 466 + h * 78; k = d * 5 + h; vis = ease((ta + 0.25 - k * 0.035) / 0.15)
            rrect(L, x - 80, y - 32, x + 80, y + 32, 10, fill=(238, 243, 241))
            if PLAN[h][d] and vis > 0: c = (MINT, PARENT, GOLD, (205, 130, 95))[(d * 2 + h) % 4]; rrect(L, x - int(80 * vis), y - 32, x + int(80 * vis), y + 32, 10, fill=c)
    p = an(tn - 0.05, 0.25); w2 = ta > te - 0.72
    if p > 0.02:
        s = 1.35 - 0.35 * p; w, h = 400 * s, 84 * s; rpoly(L, 540, 625, w * 2, h * 2, -7, WHITE, MINT if w2 else RED, 14)
        M = Image.new("RGBA", (900, 200), (0, 0, 0, 0)); ImageDraw.Draw(M).text((450, 100), "Erwartet niemand." if w2 else "20 h pro Stunde?", font=HEAD(84), fill=(DG if w2 else RED) + (int(255 * p),), anchor="mm"); M = M.rotate(7, Image.BICUBIC, expand=True)
        im = Image.fromarray(L); im.paste(M, (540 - M.width // 2, 625 - M.height // 2), M); L = np.array(im)
    froh = ta > T(3, "erwartet"); gesicht(L, 300, 1040, 130, MINT, "froh" if froh else "sorge")
    for k, x in enumerate((560, 730, 900)): gesicht(L, x, 1050 - int(5 * abs(math.sin(ta * 4 + k))), 118, LEUTE[(1, 3, 4)[k]], "froh")
    return L
def f4(L):
    ta = zeit(); tafel(L, "Was die Prüfer sehen wollen", 76); tk, tz = T(4, "kannst"), T(4, "Zeit")
    p = an(tk - 0.1, 0.3)
    # Rampenlicht
    if p > 0.02:
        ov = L.copy(); cv2.fillPoly(ov, [np.array([(300, 312), (400, 312), (560, 1112), (130, 1112)], np.int32)], (255, 246, 205), AA); L[:] = cv2.addWeighted(ov, 0.85 * p, L, 1 - 0.85 * p, 0)
    rrect(L, 560, 350, 1010, 640, 14, fill=DG, line=HOLZ, th=14)
    wx = ease((ta - tz + 0.15) / 0.3)
    if wx < 0.5: lab(785, 455, "Zeig, was", 74, WHITE, min(1, 1 - wx * 2), DG); lab(785, 545, "du kannst!", 74, GOLD, min(an(0.7, 0.2), 1 - wx * 2), DG)
    else: clock(L, 652, 495, 66, -90 + ta * 300, 200 + ta * 25, GOLD, 10); lab(862, 455, "mit genug", 50, WHITE, wx * 2 - 1, DG); lab(862, 530, "Zeit", 80, GOLD, wx * 2 - 1, DG)
    h = -14 * abs(math.sin(ta * 6)) if ta > tk else 0; gesicht(L, 345, int(1016 + h), 175, MINT, "neutral" if ta < 0.6 else "froh", 1)
    for k, (x, y, r) in enumerate(((160, 790, 38), (345, 670, 52), (520, 800, 38))):
        q = an(tk + 0.1 * k, 0.25)
        if q > 0.02: star(L, x, y, int(r * q) + int(4 * math.sin(ta * 6 + k)), GOLDD if k != 1 else GOLD); 
    tisch(L, 560, 1060, 1078)
    for k, x in enumerate((640, 810, 980)):
        gesicht(L, x, 985 - int(4 * abs(math.sin(ta * 2.5 + k))), 104, LEUTE[(0, 4, 3)[k]], "froh" if ta > tk + 0.2 + 0.12 * k else "neutral", -1)
    tisch(L, 560, 1060, 1078)
    for k, x in enumerate((640, 810, 980)): blatt(L, x - 14, 1050, 84, 54, -4, 2, WHITE); stift(L, int(x + 10 + 8 * math.sin(ta * 11 + k)), int(1050 + 6 * math.sin(ta * 17 + k)), -55, 80)
    return L
KART = (("Einstieg", 1), ("Plakat", 0), ("Versuch", 1), ("Rollenspiel", 0), ("Tippkarten", 1))
def f5(L):
    ta = zeit(); tafel(L, "Was bleibt davon?", 88); ts, tp, te = T(5, "speckst"), T(5, "pickst"), T(5, "einzelne")
    rrect(L, 60, 345, 560, 1112, 22, fill=(203, 230, 223), line=DG, th=6); lab(310, 398, "Lehrprobe", 62, DG, 1, (203, 230, 223))
    kx = int(420 * (1 - ease((ta + 0.25) / 0.9))); gesicht(L, 820 + kx, 850 - int((14 if kx > 4 else 5) * abs(math.sin(ta * (8 if kx > 4 else 3)))), 150, MINT, "froh", -1 if ta < te else 0)
    # Tasche fuer den Alltag
    lf = 0; g = 0
    cv2.ellipse(L, (820 + kx, 960), (86, 66), 0, 180, 360, HOLZ, 16, AA)
    flug = []
    for k, (s, gut) in enumerate(KART):
        y = 490 + k * 124; w = 1; x = 310; a = 0
        if not gut:
            q = min(max((ta - ts - 0.18 * lf) / 0.6, 0), 1); lf += 1
            if q >= 1: rrect(L, 95, y - 48, 525, y + 48, 16, line=fade(GREY, (203, 230, 223), 0.6), th=4); continue
            x = 310 - 620 * q * q; a = -40 * q; y = y + 380 * q * q
        else:
            q = min(max((ta - tp - 0.32 * g) / 0.5, 0), 1); g += 1; e = q * q * (3 - 2 * q)
            if q > 0: rrect(L, 95, y - 48, 525, y + 48, 16, line=fade(GREY, (203, 230, 223), 0.6), th=4)
            if q >= 1: continue
            x = lerp(310, 820, e); y = lerp(y, 985, e) - 200 * math.sin(math.pi * e); w = 1 - 0.35 * e; flug.append((x, y, w, s)); 
            if q > 0: continue
        rpoly(L, x, y, 430 * w, 96 * w, a, WHITE if not gut else HELLGOLD if ta > tp - 0.2 else WHITE, INK, 6)
        vis = an(0.25 * k - 0.05, 0.2) if k else 1
        dreh(L, x, y, s, 58, INK, a, vis)
    for x, y, w, s in flug:
        if x > 311: rpoly(L, x, y, 430 * w, 96 * w, 0, HELLGOLD, INK, 6); lab(int(x), int(y), s, int(58 * w), INK, min(1, max(0, (740 - x) / 60)), HELLGOLD)
    da = sum(1 for k in range(3) if ta > tp + 0.32 * k + 0.45)
    for k in range(da): rpoly(L, 730 + k * 90, 962, 74, 90, -12 + 12 * k, HELLGOLD, INK, 5)
    rrect(L, 650 + kx, 960, 990 + kx, 1150, 28, fill=(176, 122, 74), line=INK, th=7); lab(820 + kx, 1055, "Alltag", 74, WHITE, 1, (176, 122, 74))
    if da == 3: pille(L, 580, 520, 1050, 630, "Weniger Aufwand", 46, an(tp + 1.1, 0.25))
    return L
def f6(L):
    ta = zeit(); to = T(6, "oder"); lab(540, 215, "Lehrprobe:", 100, WHITE, 1, DG); lab(540, 325, "Hat sie sich gelohnt?", 92, GOLD, 1, DG)
    # Waage kippt mit der Frage
    k = -9 * math.cos(math.pi * ease((ta - to + 0.1) / 0.5)) + 1.6 * math.sin(ta * 4)
    cx, cy = 540, 560; cv2.line(L, (cx, cy), (cx, 1040), WHITE, 16, AA); cv2.circle(L, (cx, cy), 22, GOLD, -1, AA); rrect(L, 420, 1030, 660, 1060, 10, fill=WHITE)
    e = [tr(cx, cy, k, d, 0) for d in (-300, 300)]; cv2.line(L, tuple(int(v) for v in e[0]), tuple(int(v) for v in e[1]), WHITE, 16, AA)
    for j, ((x, y), z1, z2) in enumerate(zip(e, ("Hat was", "Zu viel"), ("gebracht", "Aufwand"))):
        x, y = int(x), int(y); on = (ta >= to) == (j == 1); c = GOLD if on else BODEND
        for s in (-1, 1): cv2.line(L, (x, y), (x + s * 120, y + 190), WHITE, 7, AA)
        rrect(L, x - 205, y + 190, x + 205, y + 380, 34, fill=c, line=GOLD, th=7); f = DG if on else WHITE; lab(x, y + 247, z1, 64, f, 1, c); lab(x, y + 322, z2, 64, f, 1, c)
    return L
F = film({1: f1, 2: f2, 3: f3, 4: f4, 5: f5, 6: f6}, ["LEHRPROBE", "WIE WEIT DAS GEHT", "ALLTAG", "DER SINN", "WAS BLEIBT", "UND BEI DIR?"],
    {1: [4, 1, 3, 1], 2: [4, 2, 3, 2], 3: [5, 3, 3], 4: [5, 3, 2, 3], 5: [3, 2, 3, 3, 3], 6: [4, 2, 2, 4]},
    boden={1: (1112, BODEND), 6: (1060, BODEND)},
    cover=3.6, sfx=[(2, T(2, "Kästchen"), "whoosh", 0.18), (3, T(3, "nicht"), "switch", 0.25), (5, T(5, "speckst"), "whip", 0.22)])
if __name__ == "__main__": los(F)
