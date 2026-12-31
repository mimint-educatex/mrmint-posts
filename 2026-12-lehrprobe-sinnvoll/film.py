# Lehrprobe, Fassung 4: was wirklich in den Stunden steckt, wozu das gut ist und was bleibt. Bauen: python3 film.py
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "reel_stimme"))
from basis import *
lade()
def f1(L):
    ta = zeit(); titel("10 bis 20 Stunden", "Vorbereitung für", "EINE Lehrprobe.", (106, 92, 100))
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
    if p > 0.02: 
        yy = int(945 + (1 - p) * 60); rrect(L, 745, yy - 135, 1000, yy + 133, 14, fill=PAPER, line=INK, th=6); lab(872, yy - 103, "Plan", 46, DG, p, PAPER)
        for k, (z, c) in enumerate((("Ziel", RED), ("Einstieg", GOLD), ("Erarbeitung", MINT), ("Sicherung", PARENT))):
            q = an(T(1, "eine") + 0.1 + 0.22 * k, 0.2)
            if q > 0.02: rrect(L, 762, yy - 70 + 50 * k, 762 + int(221 * q), yy - 28 + 50 * k, 8, fill=c)
            if q > 0.95: lab(872, yy - 48 + 50 * k, z, 32, DG if k == 1 else WHITE, 1, c)
    return L
def an2(t, d): return an(t + T(4, "Aber") - 0.1, d)
def f2(L):
    ta = zeit(); tafel(L, "Was steckt da alles drin?", 84); tz, ts, ta_, tm, tk = T(2, "Ziel"), T(2, "sehen"), T(2, "Aufbau"), T(2, "Methoden"), T(2, "kennt")
    a, b, c = an(tz - 0.25, 0.3), an(T(2, "klarer") - 0.1, 0.3), an(tm - 0.15, 0.3); jetzt = 0 if ta < T(2, "klarer") - 0.1 else 1 if ta < tm - 0.15 else 2
    ein = [int(1100 * (1 - ease((ta + 0.25 - 0.16 * k) / 0.35))) for k in range(3)]  # Karten fliegen nacheinander ein
    if max(ein) > 0:
        for (y0, y1, n, yt, xt), o in zip(((340, 582, "Ziel", 405, 285), (602, 800, "Aufbau", 648, 85), (820, 1112, "Methode", 868, 85)), ein):
            if o < 1000: karte(L, 50 + o, y0, 1030 + o, y1, 0.0, False); lab(xt + o, yt, n, 74 if n == "Ziel" else 66, DG, 0.8, an="lm")
            if n == "Ziel" and o < 1000: [cv2.circle(L, (170 + o, 461), int(r * 0.55), fade(col, (232, 244, 240), 0.25), -1, AA) for r, col in ((82, RED), (56, WHITE), (30, RED))]
        return L
    # 1 Ziel, am Ende sichtbar
    karte(L, 50, 340, 1030, 582, a, jetzt == 0)
    for r, col in ((82, RED), (56, WHITE), (30, RED)): cv2.circle(L, (170, 461), int(r * max(a, 0.55)), fade(col, (232, 244, 240), max(a, 0.25)), -1, AA)
    lab(285, 405, "Ziel", 74, DG, max(a, 0.8), an="lm"); lab(285, 476, "Jeder berechnet am Ende", 42, INK, a, h=False, an="lm"); lab(285, 528, "eine Dreiecksfläche.", 42, INK, a, h=False, an="lm")
    p = an(ts - 0.1, 0.25)
    if p > 0.02: cv2.fillPoly(L, [np.array([(850, 540), (980, 540), (915, 420)], np.int32)], TINT, AA); cv2.polylines(L, [np.array([(850, 540), (980, 540), (915, 420)], np.int32)], True, INK, 6, AA); plakette(L, 975, 400, 48, p)
    # 2 Aufbau
    karte(L, 50, 602, 1030, 800, b, jetzt == 1); lab(85, 648, "Aufbau", 66, DG, max(b, 0.8), an="lm")
    for k, (s, w) in enumerate((("Einstieg", 260), ("Erarbeitung", 340), ("Sicherung", 290))):
        x = 85 + (0, 275, 630)[k]; q = an(T(2, "klarer") + 0.3 * k, 0.25)
        if q > 0.02: rrect(L, x, 692, x + int(w * q), 776, 16, fill=(GOLD, MINT, PARENT)[k], line=INK, th=5)
        if q > 0.97: lab(x + w // 2, 735, s, 46, DG if k == 0 else WHITE, q, (GOLD, MINT, PARENT)[k])
    # 3 Methoden, die die Klasse kennt
    karte(L, 50, 820, 1030, 1112, c, jetzt == 2); lab(85, 868, "Methode", 66, DG, max(c, 0.8), an="lm")
    if c > 0.02:
        for k, x in enumerate((180, 330, 480, 630)): gesicht(L, x, 1062 - int((14 if ta > tk else 4) * abs(math.sin(ta * (8 if ta > tk else 3) + k))), 92, KINDER[k], "froh" if ta > T(2, "Klasse") else "neutral", 1)
        q = an(T(2, "Klasse"), 0.25)
        if q > 0.02: sprech(L, 660, 855, 1005, 960, 700, ["Kennen wir!"], 50, q)
    return L
def f3(L):
    ta = zeit(); tafel(L, "Und das perfekte Arbeitsblatt?", 76); td, tu = T(3, "davon"), T(3, "Unwichtigste"); q = ease((ta - td) / 0.45)
    R = ("Ziel", "Aufbau", "Methode", "Arbeitsblatt")
    for k, s in enumerate(R):
        y = 420 + k * 148; p = an(td - 0.05 + 0.12 * k, 0.25) if k < 3 else ease((ta - tu + 0.05) / 0.3); w = 600
        if p <= 0.02: continue
        c = GOLD if k < 3 else GREYL; rrect(L, 60, y - 60, 60 + int(w * p), y + 60, 22, fill=c, line=INK, th=6)
        if p > 0.7: (check(L, 122, y, 52, DG, 13, p) if k < 3 else cv2.line(L, (100, y), (145, y), GREY, 13, AA)); lab(190, y + 2, s, 66, INK, p, c, an="lm")
    x, y, z = lerp(540, 830, q), lerp(700, 945, q), lerp(1.0, 0.36, q)
    w, h = 460 * z, 600 * z; rpoly(L, x, y, w, h, -3 * (1 - q) + 8 * q, PAPER, INK, 7)
    for k in range(4):
        yy = y - h * 0.32 + k * h * 0.21; xx = x - w * 0.34; b = w * 0.17; rpoly(L, xx, yy, b, b, 0, HELLGOLD, INK, max(int(6 * z), 3)); check(L, xx - 1, yy + 1, b * 0.6, MINT, max(int(11 * z), 4), an(0.12 * k + 0.2, 0.15))
        for j in range(2): cv2.line(L, (int(x - w * 0.18), int(yy - b * 0.2 + j * b * 0.5)), (int(x + w * (0.36 - 0.13 * j)), int(yy - b * 0.2 + j * b * 0.5)), GREY, max(int(11 * z), 4), AA)
    if ta < td - 0.05: rx = 288 + 6 * math.sin(ta * 9); rrect(L, int(rx - 40), 420, int(rx + 30), 985, 6, fill=GOLD, line=INK, th=5); [cv2.line(L, (int(rx + 30 - (32 if k % 5 == 0 else 18)), 436 + k * 21), (int(rx + 27), 436 + k * 21), INK, 4, AA) for k in range(26)]; pille(L, 360, 1020, 720, 1100, "auf 1 mm genau", 44, an(0.7, 0.2))
    elif q > 0.3: gesicht(L, 965, 1052, 105, MINT, "froh", -1)
    return L
PLAN = ((1, 1, 0, 1, 1), (1, 0, 1, 1, 1), (0, 1, 1, 1, 0), (1, 1, 1, 0, 1), (1, 1, 0, 1, 0))
def alltag(L):
    ta = zeit(); tafel(L, "Und im Alltag?", 92); tn, te = 0.35, (T(4, "niemand") + 0.75)
    rrect(L, 92, 352, 1012, 868, 20, fill=(190, 215, 207)); rrect(L, 78, 340, 998, 856, 20, fill=WHITE, line=INK, th=7)
    for d, s in enumerate(("Mo", "Di", "Mi", "Do", "Fr")):
        x = 170 + d * 184; lab(x, 390, s, 54, DG)
        for h in range(5):
            y = 466 + h * 78; k = d * 5 + h; vis = ease((ta + 0.55 - k * 0.03) / 0.15)
            rrect(L, x - 80, y - 32, x + 80, y + 32, 10, fill=(238, 243, 241))
            if PLAN[h][d] and vis > 0: c = (MINT, PARENT, GOLD, (205, 130, 95))[(d * 2 + h) % 4]; rrect(L, x - int(80 * vis), y - 32, x + int(80 * vis), y + 32, 10, fill=c)
    p = an(tn - 0.05, 0.25); w2 = ta > te - 0.72
    if p > 0.02:
        s = 1.35 - 0.35 * p; w, h = 400 * s, 84 * s; rpoly(L, 540, 625, w * 2, h * 2, -7, WHITE, MINT if w2 else RED, 14)
        M = Image.new("RGBA", (900, 200), (0, 0, 0, 0)); ImageDraw.Draw(M).text((450, 100), "Erwartet niemand." if w2 else "20 h pro Stunde?", font=HEAD(84), fill=(DG if w2 else RED) + (int(255 * p),), anchor="mm"); M = M.rotate(7, Image.BICUBIC, expand=True)
        im = Image.fromarray(L); im.paste(M, (540 - M.width // 2, 625 - M.height // 2), M); L = np.array(im)
    froh = ta > T(4, "erwartet"); gesicht(L, 300, 1040, 130, MINT, "froh" if froh else "sorge")
    for k, x in enumerate((560, 730, 900)): gesicht(L, x, 1050 - int(5 * abs(math.sin(ta * 4 + k))), 118, LEUTE[(1, 3, 4)[k]], "froh")
    return L
def pruefer(L):
    ta = zeit() - T(4, "Aber") + 0.1; tafel(L, "Was die Prüfer sehen wollen", 76); tk, tz = T(4, "kannst") - T(4, "Aber") + 0.1, T(4, "Zeit") - T(4, "Aber") + 0.1
    p = an2(tk - 0.1, 0.3)
    # Rampenlicht
    if p > 0.02:
        ov = L.copy(); cv2.fillPoly(ov, [np.array([(300, 312), (400, 312), (560, 1112), (130, 1112)], np.int32)], (255, 246, 205), AA); L[:] = cv2.addWeighted(ov, 0.85 * p, L, 1 - 0.85 * p, 0)
    rrect(L, 560, 350, 1010, 640, 14, fill=DG, line=HOLZ, th=14)
    wx = ease((ta - tz + 0.15) / 0.3)
    if wx < 0.5: lab(785, 455, "Zeig, was", 74, WHITE, min(1, 1 - wx * 2), DG); lab(785, 545, "du kannst!", 74, GOLD, min(an2(0.7, 0.2), 1 - wx * 2), DG)
    else: clock(L, 652, 495, 66, -90 + ta * 300, 200 + ta * 25, GOLD, 10); lab(862, 455, "mit genug", 50, WHITE, wx * 2 - 1, DG); lab(862, 530, "Zeit", 80, GOLD, wx * 2 - 1, DG)
    h = -14 * abs(math.sin(ta * 6)) if ta > tk else 0; gesicht(L, 345, int(1016 + h), 175, MINT, "neutral" if ta < 0.6 else "froh", 1)
    for k, (x, y, r) in enumerate(((160, 790, 38), (345, 670, 52), (520, 800, 38))):
        q = an2(tk + 0.1 * k, 0.25)
        if q > 0.02: star(L, x, y, int(r * q) + int(4 * math.sin(ta * 6 + k)), GOLDD if k != 1 else GOLD); 
    tisch(L, 560, 1060, 1078)
    for k, x in enumerate((640, 810, 980)):
        gesicht(L, x, 985 - int(4 * abs(math.sin(ta * 2.5 + k))), 104, LEUTE[(0, 4, 3)[k]], "froh" if ta > tk + 0.2 + 0.12 * k else "neutral", -1)
    tisch(L, 560, 1060, 1078)
    for k, x in enumerate((640, 810, 980)): blatt(L, x - 14, 1050, 84, 54, -4, 2, WHITE); stift(L, int(x + 10 + 8 * math.sin(ta * 11 + k)), int(1050 + 6 * math.sin(ta * 17 + k)), -55, 80)
    return L
def f4(L):
    return alltag(L) if zeit() < T(4, "Aber") - 0.1 else pruefer(L)
KART = (("Klares Ziel", 1), ("Plakat", 0), ("Guter Einstieg", 1), ("Rollenspiel", 0), ("Feste Methode", 1))
def f5(L):
    ta = zeit(); tafel(L, "Was bleibt davon?", 88); ts, tp, te = T(5, "einmal"), T(5, "plant"), T(5, "später")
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
        vis = an(0.1 * k - 0.1, 0.15) if k else 1
        dreh(L, x, y, s, 52, INK, a, vis)
    for x, y, w, s in flug:
        if x > 311: rpoly(L, x, y, 430 * w, 96 * w, 0, HELLGOLD, INK, 6); lab(int(x), int(y), s, int(52 * w), INK, min(1, max(0, (800 - x) / 50)), HELLGOLD)
    da = sum(1 for k in range(3) if ta > tp + 0.32 * k + 0.45)
    for k in range(da): rpoly(L, 730 + k * 90, 962, 74, 90, -12 + 12 * k, HELLGOLD, INK, 5)
    rrect(L, 650 + kx, 960, 990 + kx, 1150, 28, fill=(176, 122, 74), line=INK, th=7); lab(820 + kx, 1055, "Alltag", 74, WHITE, 1, (176, 122, 74))
    if ta > T(5, "weniger"): pille(L, 580, 520, 1050, 630, "Weniger Aufwand", 46, an(T(5, "weniger"), 0.25))
    return L
def f6(L):
    ta = zeit(); to = T(6, "den"); lab(540, 215, "Lehrprobe:", 100, WHITE, 1, DG); lab(540, 325, "War sie es wert?", 92, GOLD, 1, DG)
    # Waage kippt mit der Frage
    k = -9 * math.cos(math.pi * ease((ta - to + 0.1) / 0.5)) + 1.6 * math.sin(ta * 4)
    cx, cy = 540, 560; cv2.line(L, (cx, cy), (cx, 1040), WHITE, 16, AA); cv2.circle(L, (cx, cy), 22, GOLD, -1, AA); rrect(L, 420, 1030, 660, 1060, 10, fill=WHITE)
    e = [tr(cx, cy, k, d, 0) for d in (-300, 300)]; cv2.line(L, tuple(int(v) for v in e[0]), tuple(int(v) for v in e[1]), WHITE, 16, AA)
    for j, ((x, y), z1, z2) in enumerate(zip(e, ("Hat was", "Zu viel"), ("gebracht", "Aufwand"))):
        x, y = int(x), int(y); on = (ta >= to) == (j == 1); c = GOLD if on else BODEND
        for s in (-1, 1): cv2.line(L, (x, y), (x + s * 120, y + 190), WHITE, 7, AA)
        rrect(L, x - 205, y + 190, x + 205, y + 380, 34, fill=c, line=GOLD, th=7); f = DG if on else WHITE; lab(x, y + 247, z1, 64, f, 1, c); lab(x, y + 322, z2, 64, f, 1, c)
    return L
F = film({1: f1, 2: f2, 3: f3, 4: f4, 5: f5, 6: f6}, ["LEHRPROBE", "20 STUNDEN WOFÜR?", "DAS UNWICHTIGSTE", "DER SINN", "WAS BLEIBT", "UND BEI DIR?"],
    {1: [4, 1, 3, 1], 2: [4, 2, 6, 3, 2, 3, 3], 3: [3, 2, 2], 4: [5, 5, 3, 3, 2], 5: [5, 2, 3, 2], 6: [3, 3]},
    boden={1: (1112, BODEND), 6: (1060, BODEND)}, cover=3.9,
    sfx=[(2, T(2, "sehen"), "mouse-click", 0.22), (3, T(3, "davon"), "whoosh", 0.18), (5, T(5, "einmal"), "whip", 0.2)])
if __name__ == "__main__": los(F)
