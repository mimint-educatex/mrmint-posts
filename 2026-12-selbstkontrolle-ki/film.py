# Selbstkontrolle, Fassung 3: Loesungen gleich mit austeilen, was schiefgeht und wie es klappt. Bauen: python3 film.py
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "reel_stimme"))
from basis import *
lade()
KI = ((230, 160, 70), (150, 120, 190), (90, 150, 200))
def loes(L, x, y, w, h, ang=0, s=40):
    rpoly(L, x, y, w, h, ang, GOLD, INK, 6); dreh(L, *tr(x, y, ang, 0, -h * 0.27), "Lösung", s, INK, ang)
    for k in range(3): a, b = tr(x, y, ang, -w * 0.3, h * (0.0 + 0.16 * k)), tr(x, y, ang, w * 0.32, h * (0.0 + 0.16 * k)); cv2.line(L, tuple(int(v) for v in a), tuple(int(v) for v in b), GOLDD, max(int(h / 26), 4), AA)
def f1(L):
    ta = zeit(); tl, tg, ta2 = T(1, "Lösungen"), T(1, "Gleich"), T(1, "Arbeitsblatt"); titel("Ich gebe meinen Schülern", "die Lösungen.", "Gleich mit dem Blatt!" if ta > tg - 0.05 else "Vor dem Rechnen?", (90, 122, 104), (205, 315, 435))
    gesicht(L, 190, 1030 - int(8 * abs(math.sin(ta * 5))), 160, MINT, "froh", 1); tisch(L, 420, 1050, 1078)
    for k, x in enumerate((520, 735, 950)):
        gesicht(L, x, 1012 - (int(20 * abs(math.sin(ta * 8 + k))) if ta > ta2 - 0.1 else 0), 118, KI[k], "neutral" if ta < tl else "oh" if ta < ta2 else "froh", -1)
    tisch(L, 420, 1050, 1078)
    for k, x in enumerate((950, 735, 520)):
        for art, t0 in ((0, tg + 0.12 * k), (1, 0.12 + 0.4 * k)):
            q = min(max((ta - t0) / 0.42, 0), 1); e = q * q * (3 - 2 * q); zx = x + (44 if art else -44); px = lerp(330 + (30 if art else 0), zx, e); py = lerp(640 + (0 if art else 18), 1046, e) - 150 * math.sin(math.pi * e); g = lerp(0.84, 0.36, e)
            if q <= 0 and k < 2: continue
            if art: loes(L, px, py, 230 * g, 290 * g, 7 * (1 - e) + 4 + 4 * math.sin(ta * 4) * (1 - e), max(int(58 * g), 18))
            else: blatt(L, px - (170 * (1 - e)), py, 230 * g, 290 * g, -7 * (1 - e) - 4, 5, WHITE)
    return L
def f2(L):
    ta = zeit(); tafel(L, "Sie prüfen sich selbst", 88); rrect(L, 70, 345, 600, 815, 18, fill=PAPER, line=INK, th=7); lab(335, 398, "Arbeitsblatt", 56, DG, 1, PAPER); rrect(L, 640, 345, 1010, 815, 18, fill=GOLD, line=INK, th=7); lab(825, 398, "Lösung", 60, DG, 1, GOLD)
    for k, (s, g, r) in enumerate((("7 · 8 = 56", 1, "56"), ("6 · 9 = 54", 1, "54"), ("8 · 9 = 74", 0, "72"))):
        y = 500 + k * 115; lab(110, y, s, 62, INK, 1, PAPER, an="lm"); lab(825, y, r, 66, INK, 1, GOLD); p = an(0.1 + 0.3 * k, 0.2)
        if p > 0.02: (check(L, 545, y, 58, MINT, 13, p) if g else cross(L, 545, y, 24, p, 12, RED))
    x = lerp(800, 610, 0.5 + 0.5 * math.cos(ta * 6)); gesicht(L, 540, 1045, 130, KI[0], "froh", math.sin(ta * 6)); kk = min(max((ta - 0.1) / 0.3, 0), 2.99); stift(L, int(572 + 10 * math.sin(ta * 20)), int(515 + 115 * (int(kk) + ease((kk % 1 - 0.6) / 0.4) if kk < 2 else 2)), 50, 170); 
    return L
def f3(L):
    ta = zeit(); td, tu, tg, tr_ = T(3, "Deshalb"), T(3, "Umgang"), T(3, "geübt"), T(3, "Ritual"); w = ease((ta - td + 0.1) / 0.3)
    tafel(L, "Und wenn sie abschreiben?" if ta < td else "Üben, bis es Ritual ist", 84)
    if w < 1:
        o = int(-1100 * w * w)
        rrect(L, 110 + o, 1076, 1000 + o, 1110, 8, fill=HOLZ, line=INK, th=5); gesicht(L, 470 + o, 985, 185, KI[0], "neutral" if ta < T(3, "abschreiben") else "froh", 1)
        loes(L, 830 + o, 900, 250, 320, 6, 60); blatt(L, 330 + o, 1052, 230, 70, -3, 0, WHITE)
        n = min(max((ta - 0.2) / 1.4, 0), 1); cv2.line(L, (250 + o, 1052), (int(250 + 150 * n) + o, 1046), INK, 7, AA); stift(L, int(255 + 150 * n) + o, 1046, -60, 170)
        p = an(T(3, "abschreiben") - 0.1, 0.25)
        for k in range(3):
            q = (ta * 1.3 + k / 3) % 1; lab(int(lerp(760, 400, q)) + o, int(lerp(700, 1000, q) - 260 * math.sin(math.pi * q)), ("56", "54", "72")[k], 60, GOLDD, (0 if 330 < lerp(760, 400, q) < 640 and lerp(700, 1000, q) - 260 * math.sin(math.pi * q) > 640 else 1) * p * math.sin(math.pi * q), WAND)
        if o > -500: sprech(L, 90 + o, 360, 700 + o, 540, 430 + o, ["Schnell abmalen ..."], 58, p, WHITE, KI[0])
    if w > 0:
        o = int(1100 * (1 - w)); cx, cy = 540 + o, 620; S = ("Rechnen", "Vergleichen", "Verbessern"); akt = int(max(ta - tu, 0) / 0.42) % 3 if ta > tu else 0
        cv2.circle(L, (cx, cy), 190, TINT, 26, AA); a0 = (ta - td) * 210
        for k in range(3): cv2.ellipse(L, (cx, cy), (190, 190), a0 + 120 * k, 0, 70, MINT, 26, AA); a = math.radians(a0 + 120 * k + 70); e = (cx + 190 * math.cos(a), cy + 190 * math.sin(a)); d = (-math.sin(a), math.cos(a)); n = (math.cos(a), math.sin(a)); cv2.fillPoly(L, [np.array([(e[0] + d[0] * 46, e[1] + d[1] * 46), (e[0] + n[0] * 38, e[1] + n[1] * 38), (e[0] - n[0] * 38, e[1] - n[1] * 38)], np.int32)], MINT, AA)
        for k, (x, y) in enumerate(((cx, 420), (cx + 235, 740), (cx - 235, 740))):
            on = k == akt; c = GOLD if on else WHITE; rrect(L, x - 205, y - 56, x + 205, y + 56, 28, fill=c, line=DG, th=7); lab(x, y + 2, S[k], 60, DG, 1, c)
        if ta > tr_ - 0.15: pille(L, 390, 575, 690, 670, "Ritual", 66, an(tr_ - 0.15, 0.25), GOLD, DG)
        else: gesicht(L, cx, 640, 82, KI[0], "froh")
        for k, s in enumerate(("Mo", "Di", "Mi", "Do", "Fr")):
            x = 180 + k * 180 + o; p = an(tg - 0.1 + 0.28 * k, 0.2); rrect(L, x - 76, 880, x + 76, 1085, 16, fill=WHITE, line=INK, th=6); lab(x, 925, s, 54, DG)
            if p > 0.02: check(L, x - 4, 1010, 78, MINT, 17, p)
    return L
def f4(L):
    ta = zeit(); tafel(L, "Ehrlich: nicht immer", 92); tn, tj, tk = T(4, "nicht"), T(4, "jeder"), T(4, "Klasse")
    for k, x in enumerate((195, 540, 885)):
        gut = k != 1; p = an(0.35 + 0.35 * k, 0.25) if gut else an(tn - 0.05, 0.25); f = (200, 234, 222) if gut else (250, 214, 208)
        rrect(L, x - 160, 350, x + 160, 1110, 22, fill=fade(f, WHITE, p), line=INK, th=6); lab(x, 412, ("Klasse A", "Klasse B", "Klasse C")[k], 56, DG, 1, fade(f, WHITE, p))
        cha = not gut and ta > tn
        for j, (dx, y) in enumerate(((-75, 690), (75, 690), (-75, 850), (75, 850))):
            z = 10 * math.sin(ta * 17 + j * 2) if cha else 0; h = -26 * abs(math.sin(ta * 9 + j * 1.3)) if cha else 0
            gesicht(L, x + dx + z, y + h, 78, (KI + LEUTE)[(k * 2 + j) % 6], "froh" if gut and p > 0.5 else "oh" if cha and j % 2 else "neutral", (1 if j % 2 == 0 else -1) if cha else 0)
        if gut: 
            if p > 0.02: plakette(L, x, 1010, 66, p, True)
        else:
            if p > 0.02: plakette(L, x, 1010, 66, p, False)
        if cha:
            for j in range(3): q = (ta * 1.1 + j / 3) % 1; rpoly(L, x - 130 + 260 * q, 560 - 90 * math.sin(math.pi * q), 44, 34, 360 * q, WHITE, INK, 4)
    return L
def f5(L):
    ta = zeit(); lab(540, 215, "Und deine Klasse?", 104, WHITE, 1, DG); lab(540, 325, "Lösungen gleich mitgeben?", 72, GOLD, 1, DG); k = int(max(ta, 0) / 0.5) % 2
    loes(L, 540, 590, 270, 340, 3 * math.sin(ta * 4), 66)
    for j, (x, s) in enumerate(((250, "Ja"), (830, "Nein"))):
        c = GOLD if j == k else BODEND; rrect(L, x - 180, 830, x + 180, 960, 40, fill=c, line=GOLD, th=8); lab(x, 897, s, 88, DG if j == k else WHITE, 1, c)
    gesicht(L, 540, 1050 - int(6 * abs(math.sin(ta * 5))), 118, MINT, "froh", -1 if k == 0 else 1)
    return L
F = film({1: f1, 2: f2, 3: f3, 4: f4, 5: f5}, ["SELBSTKONTROLLE", "SO GEHT ES", "MIT ÜBUNG", "EHRLICH", "UND DU?"],
    {1: [4, 2, 2, 2], 2: [2, 2], 3: [2, 2, 3, 3, 2, 3, 3], 4: [2, 3, 3], 5: [4, 3]}, cover=1.75,
    sfx=[(1, T(1, "Gleich"), "whip", 0.2), (3, T(3, "Deshalb") - 0.1, "whoosh", 0.2), (4, T(4, "nicht"), "switch", 0.22)])
if __name__ == "__main__": los(F)
