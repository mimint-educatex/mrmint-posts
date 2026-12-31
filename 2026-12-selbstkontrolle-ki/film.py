# Selbstkontrolle, Fassung 4: warum Loesungen am Platz besser sind als Vergleichen im Plenum. Bauen: python3 film.py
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
    ta = zeit(); tafel(L, "Vergleichen im Plenum", 90); tw, ta_ = T(2, "warten"), T(2, "andere")
    rrect(L, 330, 340, 830, 620, 14, fill=DG, line=HOLZ, th=14); A = ("a) 56", "b) 54", "c) 72", "d) 63")
    for k, s in enumerate(A): p = an(-0.2 + 0.85 * k, 0.3); lab(460 + (k % 2) * 240, 425 + (k // 2) * 115, s, 70, WHITE, p, DG)
    gesicht(L, 180, 600, 150, MINT, "neutral", 1); tisch(L, 50, 310, 676, 26); clock(L, 935, 480, 88, -90 + ta * 160, 180 + ta * 13, GOLDD, 9); sg = int(min(max((ta + 0.2) / 0.85, 0), 3))
    tisch(L, 40, 1040, 1078)
    b1, b2 = an(tw - 0.1, 0.25), an(ta_ - 0.1, 0.25)
    if b1 > 0.02: sprech(L, 60, 760, 400, 865, 200, ["Schon fertig ..."], 44, b1)
    if b2 > 0.02: sprech(L, 660, 760, 1030, 865, 860, ["Moment noch!"], 48, b2)
    gesicht(L, 220, 1028 + int(8 * b1), 112, KI[0], "froh" if ta < tw else "muede", 0); gesicht(L, 540, 1028, 112, KI[1], "neutral", 0); gesicht(L, 860 + (4 * math.sin(ta * 26) if b2 > 0.5 else 0), 1028, 112, KI[2], "neutral" if ta < ta_ else "sorge", -1)
    tisch(L, 40, 1040, 1078)
    for k, x in enumerate((300, 620, 780)): blatt(L, x, 1056, 120, 46, -3, 2, WHITE)
    stift(L, int(620 + 4 * math.sin(ta * 9)), 1050, -55, 95); stift(L, int(770 + 22 * math.sin(ta * (24 if b2 > 0.5 else 12))), 1050, -50, 95)
    return L
def f3(L):
    ta = zeit(); Z = (T(3, "kontrolliert"), T(3, "Tempo"), T(3, "sofort")); tafel(L, "Jeder in seinem Tempo", 90); rrect(L, 70, 345, 600, 815, 18, fill=PAPER, line=INK, th=7); lab(335, 398, "Arbeitsblatt", 56, DG, 1, PAPER); rrect(L, 640, 345, 1010, 815, 18, fill=GOLD, line=INK, th=7); lab(825, 398, "Lösung", 60, DG, 1, GOLD)
    for k, (s, g, r) in enumerate((("7 · 8 = 56", 1, "56"), ("6 · 9 = 54", 1, "54"), ("8 · 9 = 74", 0, "72"))):
        y = 500 + k * 115; lab(110, y, s, 62, INK, 1, PAPER, an="lm"); lab(825, y, r, 66, INK, 1, GOLD); p = an(Z[k], 0.2)
        if p > 0.02: (check(L, 545, y, 58, MINT, 13, p) if g else cross(L, 545, y, 24, p, 12, RED))
    c = an(T(3, "stimmt") - 0.35, 0.3)
    if c > 0.02: cv2.line(L, (296, 736), (int(296 + 78 * c), 724), RED, 10, AA); lab(440, 730, "72", 62, MINT, c, PAPER)
    x = lerp(800, 610, 0.5 + 0.5 * math.cos(ta * 6))
    for j, (x, n0, v) in enumerate(((225, 3, 1.1), (540, 1, 2.0), (855, 2, 2.9))):
        nr = n0 + int(max(ta, 0) / v); gesicht(L, x, 1050 - int(4 * abs(math.sin(ta * 3 + j))), 104, KI[j], "froh", 0); rrect(L, x + 42, 985, x + 172, 1050, 20, fill=GOLD if j == 0 else WHITE, line=INK, th=5); lab(x + 107, 1019, f"Nr. {nr}", 40, DG, 1, GOLD if j == 0 else WHITE)
    kk = 0 if ta < Z[1] - 0.35 else 1 if ta < Z[2] - 0.35 else 2; stift(L, int(572 + 10 * math.sin(ta * 20)), int(515 + 115 * (kk - 1 + ease((ta - Z[kk] + 0.35) / 0.3) if kk else 0)), 50, 170); 
    return L
def f4(L):
    ta = zeit(); th, tb = T(4, "helfen"), T(4, "brauchen"); tafel(L, "Und du hast Zeit zu helfen", 84); g = ease((ta - T(4, "und") + 0.1) / 0.9)
    p = an(T(4, "spart") - 0.1, 0.3)
    cv2.circle(L, (205, 470), 105, fade(TINT, WAND, p), -1, AA); clock(L, 205, 470, 100, -90 - 200 * ease(ta / 0.9), 180, DG, 11)
    if p > 0.02: pille(L, 340, 415, 780, 525, "spart Zeit", 70, p, MINT)
    lx = int(lerp(-300, 655, g)); gesicht(L, lx, 1012 - int((16 if 0 < g < 1 else 5) * abs(math.sin(ta * 9))), 160, MINT, "froh", 1)
    # zwei arbeiten selbst, eine meldet sich
    for k, x in enumerate((190, 430)):
        gesicht(L, x, 1024 - int(4 * abs(math.sin(ta * 3 + k))), 118, KI[k], "froh", 0)
    m = ta < T(4, "gerade"); hx = 890; gesicht(L, hx, 1024, 118, KI[2], "sorge" if m else "froh", -1)
    if m: cv2.line(L, (hx + 78, 1050), (hx + 105 + int(6 * math.sin(ta * 9)), 850), KI[2], 30, AA); cv2.circle(L, (hx + 105 + int(6 * math.sin(ta * 9)), 838), 24, KI[2], -1, AA)
    q = an(-0.2, 0.2)
    if m: sprech(L, 700, 640, 1035, 760, 880, ["Ich hänge fest"], 46, q)
    if not m: sprech(L, 470, 600, 900, 725, 640, ["Schau mal hier!"], 52, an(T(4, "gerade"), 0.25))
    tisch(L, 40, 1040, 1078)
    for k, x in enumerate((130, 370, 830)): blatt(L, x, 1056, 100, 44, -3, 2, WHITE); loes(L, x + 105, 1046, 76, 92, 5, 18)
    if m is False: check(L, hx + 105, 905, 70, MINT, 16, an(tb, 0.25))
    return L
def ueben(L):
    ta = zeit(); td, tu, tg, tr_ = T(5, "Deshalb"), T(5, "Umgang") - 0.6, T(5, "Umgang") - 0.2, T(5, "üben"); w = ease((ta - td + 0.1) / 0.3)
    tafel(L, "Und wenn sie abschreiben?" if ta < td else "Umgang mit Lösungen üben", 84)
    if w < 1:
        o = int(-1100 * w * w)
        rrect(L, 110 + o, 1076, 1000 + o, 1110, 8, fill=HOLZ, line=INK, th=5); gesicht(L, 470 + o, 985, 185, KI[0], "neutral" if ta < T(5, "abschreiben") else "froh", 1)
        loes(L, 830 + o, 900, 250, 320, 6, 60); blatt(L, 330 + o, 1052, 230, 70, -3, 0, WHITE)
        n = min(max((ta - 0.2) / 1.4, 0), 1); cv2.line(L, (250 + o, 1052), (int(250 + 150 * n) + o, 1046), INK, 7, AA); stift(L, int(255 + 150 * n) + o, 1046, -60, 170)
        p = an(T(5, "abschreiben") - 0.1, 0.25)
        for k in range(3):
            q = (ta * 1.3 + k / 3) % 1; lab(int(lerp(760, 400, q)) + o, int(lerp(735, 1000, q) - 260 * math.sin(math.pi * q)), ("56", "54", "72")[k], 60, GOLDD, (0 if 330 < lerp(760, 400, q) < 640 and lerp(700, 1000, q) - 260 * math.sin(math.pi * q) > 640 else 1) * p * math.sin(math.pi * q), WAND)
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
            x = 180 + k * 180 + o; p = an(tg - 0.1 + 0.16 * k, 0.2); rrect(L, x - 76, 880, x + 76, 1085, 16, fill=WHITE, line=INK, th=6); lab(x, 925, s, 54, DG)
            if p > 0.02: check(L, x - 4, 1010, 78, MINT, 17, p)
    return L
def klassen(L):
    ta = zeit() - T(5, "und") + 0.12; tafel(L, "Nicht mit jeder Klasse", 92); tn, tj, tk = 0.75, 0, 0
    for k, x in enumerate((195, 540, 885)):
        gut = k != 1; p = ease((ta - 0.15 - 0.15 * k) / 0.2) if gut else ease((ta - tn) / 0.2); f = (200, 234, 222) if gut else (250, 214, 208)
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
    return ueben(L) if zeit() < T(5, "und") - 0.12 else klassen(L)
def f6(L):
    ta = zeit(); lab(540, 215, "Was machst du?", 110, WHITE, 1, DG); lab(540, 325, "Plenum oder Selbstkontrolle?", 70, GOLD, 1, DG); k = 0 if ta < T(6, "oder") else 1 if ta < T(6, "Was") else int((ta - T(6, "Was")) / 0.35) % 2
    def plenum(L, x, y): rrect(L, x - 130, y - 110, x + 130, y + 25, 10, fill=DG, line=HOLZ, th=10); lab(x, y - 42, "a) 56", 60, WHITE, 1, DG); [gesicht(L, x - 80 + 80 * j, y + 88, 46, KI[j], "neutral") for j in range(3)]
    def selbst(L, x, y): blatt(L, x - 65, y, 130, 180, -5, 5, WHITE); loes(L, x + 70, y + 5, 130, 180, 5, 34)
    wahl(L, k, ("Plenum", plenum), ("Selbstkontrolle", selbst)); gesicht(L, 540, 1050 - int(6 * abs(math.sin(ta * 5))), 115, MINT, "froh", -1 if k == 0 else 1)
    return L
F = film({1: f1, 2: f2, 3: f3, 4: f4, 5: f5, 6: f6}, ["LÖSUNGEN", "IM PLENUM", "MIT DER LÖSUNG", "DEIN VORTEIL", "DER HAKEN", "UND DU?"],
    {1: [4, 2, 2, 2], 2: [2, 2, 3, 2, 3], 3: [3, 2, 2, 3, 3, 4], 4: [3, 4, 3, 2], 5: [2, 2, 3, 4, 4, 3], 6: [3, 3]}, cover=2.25,
    sfx=[(1, T(1, "Gleich"), "whip", 0.2), (4, T(4, "spart"), "switch", 0.2), (5, T(5, "Deshalb") - 0.1, "whoosh", 0.18)])
if __name__ == "__main__": los(F)
