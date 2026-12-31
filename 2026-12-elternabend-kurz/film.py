# Elternabend, Fassung 6: Gespraeche danach, warum kurz, wie kurz. Bauen: python3 film.py
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "reel_stimme"))
from basis import *
lade()
def f1(L):
    ta = zeit(); t3, t4 = T(1, "noch"), T(1, "eine")
    lab(540, 215, "Der Elternabend ist", 100, WHITE, 1, DG); lab(540, 335, "keine Sprechstunde.", 102, GOLD, 1, DG)
    pz = 1.0 if ta > t3 - 0.5 else 0.0; rot = (190, 62, 50)
    if pz > 0.02: rrect(L, 640, 425, 1030, 500, 34, fill=fade(rot, DG, pz)); lab(835, 464, "+ bis zu 60 Min", 48, WHITE, 1.0 if pz > 0.6 else 0, rot)
    clock(L, 935, 622, 95, -90 + (ta + 0.3) * 76, 180 + (ta + 0.3) * 6.3, GOLD, 11)
    gesicht(L, 905, 1030 + int(8 * min(max(ta, 0) / 4.5, 1)), 135, MINT, "neutral" if ta < 0.55 else "muede")
    zt = [-1, -1, 0.55, t3, t4]
    for k in range(5):
        if ta < zt[k]: continue
        e = 1.0 if k < 2 else ease((ta - zt[k]) / 0.35); gesicht(L, 660 - k * 142 - (1 - e) * 280, 1052 - int(6 * abs(math.sin(ta * 3.2 + k))), 112, LEUTE[k], "froh")
    for (x0, y0, x1, y1, tx, s, t0) in ((24, 590, 504, 700, 60, "Geht ganz schnell!", t4 + 0.1), (122, 745, 484, 853, 370, "Nur eine Frage!", 0.7), (500, 745, 864, 853, 650, "Haben Sie kurz?", -1)):
        sprech(L, x0, y0, x1, y1, tx, [s], 42, an(t0, 0.25), WHITE, MINT)
    return L
def termin(L, x, y, p):
    if p <= 0.02: return
    w, h = int(50 * p), int(60 * p); x, y = int(x), int(y); rrect(L, x - w, y - h, x + w, y + h, 8, fill=WHITE, line=INK, th=5); cv2.rectangle(L, (x - w + 3, y - h + 3), (x + w - 3, y - h + int(28 * p)), GOLD, -1)
    if p > 0.9: check(L, x - 2, y + 16, 44, MINT, 11, 1.0)
def f2(L):
    ta = zeit(); tafel(L, "Ein Termin ist okay", 92); ts, td, tt = T(2, "sagen"), T(2, "Dafür"), T(2, "Termin"); a = 1 - an(T(2, "Aber") - 0.1, 0.25)
    if a > 0.05: sprech(L, 60, 545, 500, 670, 300, ["Danke, das hilft!"], 48, a, WHITE, LEUTE[1]); sprech(L, 560, 400, 1010, 525, 880, ["Gern geschehen!"], 50, a, WHITE, MINT)
    b = an(T(2, "Aber") + 0.1, 0.25)
    if b > 0.02:
        sprech(L, 90, 370, 1010, 640, 870, [], 60, b)
        if ta < td - 0.1:
            for k in range(3): cv2.circle(L, (460 + 80 * k, 500 - int(16 * max(math.sin(ta * 9 - k * 0.9), 0))), 19, DG, -1, AA)
        lab(550, 460, "„Dafür machen wir", 84, DG, an(td - 0.1, 0.2)); lab(550, 562, "einen Termin.“", 88, MINT, an(T(2, "einen") - 0.1, 0.2))
    gesicht(L, 905, 1030 - int(6 * abs(math.sin(ta * 4))), 135, MINT, "froh", -1)
    for k in (3, 2, 1, 0):
        z = an(tt - 0.25 + 0.09 * k, 0.22); g = min(max((ta - tt - 0.25 - 0.08 * (3 - k)) / 0.6, 0), 1); g *= g; x = 640 - k * 155 - g * 1000; y = 1048 - int((10 if g > 0 else 5) * abs(math.sin(ta * (9 if g > 0 else 3) + k)))
        if x < -150: continue
        gesicht(L, x, y, 116, LEUTE[k], "froh" if ta < ts or z > 0.4 else "neutral", 1); termin(L, x + 36, y + 25, z)
    return L
def f3(L):
    ta = zeit(); tafel(L, "Warum kurz?", 100); tl, tk, tz = T(3, "langen"), T(3, "keiner"), T(3, "zwei"); hell = ease((ta + 0.2) / 2.6)
    rrect(L, 70, 345, 430, 645, 14, fill=fade((24, 34, 66), (150, 205, 230), hell), line=WHITE, th=12); M = L[352:639, 77:423]
    cv2.circle(M, (int(60 + 150 * hell), int(70 + 330 * hell)), 48, GOLD, -1, AA); mx = int(420 - 160 * ease((ta - 1.6) / 1.2)); cv2.circle(M, (mx, 95), 40, (245, 240, 215), -1, AA); cv2.circle(M, (mx + 19, 84), 35, tuple(int(v) for v in fade((24, 34, 66), (150, 205, 230), hell)), -1, AA)
    cv2.line(L, (250, 352), (250, 639), WHITE, 8, AA); cv2.line(L, (77, 495), (423, 495), WHITE, 8, AA)
    q = an(tz - 0.15, 0.25); clock(L, 720, 495, 140, -90 + (ta + 0.1) * 280, 30 + (ta + 0.1) * 23.3, DG, 15)
    if q > 0.02: rrect(L, 530, 432, 910, 558, 30, fill=WHITE, line=RED, th=9); lab(720, 497, "2 Stunden?", 64, INK, q); plakette(L, 912, 428, 62, an(tz + 0.3, 0.2), False)
    muede = ta > tl
    p = an(tl - 0.1, 0.25)
    if p > 0.02: pille(L, 90, 690, 990, 790, "Feierabend nach einem langen Tag", 50, p, DG)
    for k, x in enumerate((150, 345, 540, 735)): gesicht(L, x, 1024 + int(10 * ease((ta - tl - 0.1 * k) / 0.6)), 118, LEUTE[k], "muede" if ta > tl + 0.1 * k else "neutral", 0)
    gesicht(L, 940, 1016 + int(8 * ease((ta - tl) / 0.6)), 135, MINT, "muede" if muede else "froh", -1); tisch(L, 30, 1050, 1078)
    return L
PUNKTE = (("Hausaufgaben", 1), ("Material", 0), ("Ferienplan", 0), ("Regeln", 1), ("Kontakte", 0))  # Beispiele, 1 = relevant
def f4(L):
    ta = zeit(); tafel(L, "Vorher sortieren", 100); tr1, ta_, tb, tf = T(4, "relevant"), T(4, "Alles"), T(4, "Elternbrief"), T(4, "Folien")
    rrect(L, 62, 352, 632, 1124, 20, fill=(190, 215, 207)); rrect(L, 50, 340, 620, 1112, 20, fill=PAPER, line=INK, th=7); lab(335, 402, "Tagesordnung", 62, DG, 1, PAPER); cv2.line(L, (95, 452), (575, 452), GREYL, 5, AA)
    # Elternbrief und Folien rechts
    e, fo = an(tb - 0.15, 0.25), an(tf - 0.15, 0.25)
    mail(L, 845, 450, 270, fade(HELLGOLD, WAND, 0.35 + 0.65 * e), DG, 7); lab(845, 575, "Elternbrief", 56, DG, 0.4 + 0.6 * e, WAND)
    rrect(L, 715, 635, 975, 795, 14, fill=fade(HELLGOLD, WAND, 0.35 + 0.65 * fo), line=DG, th=8); [cv2.line(L, (745, 678 + 37 * k), (940 - 60 * (k % 2), 678 + 37 * k), MINT if k == 0 else GREY, 11, AA) for k in range(3)]; lab(845, 838, "Folien", 56, DG, 0.4 + 0.6 * fo, WAND)
    n0 = n1 = 0; f = HEAD(56); flug = []
    for k, (s, gut) in enumerate(PUNKTE):
        y = 520 + k * 122; da = an(0.05 + 0.24 * k, 0.2); m = 0
        if gut: m = an(tr1 - 0.1 + 0.25 * n0, 0.25); n0 += 1
        else: g = min(max((ta - ta_ - 0.1 - 0.28 * n1) / 0.55, 0), 1); n1 += 1
        if da < 0.05: continue
        if gut and m > 0: rrect(L, 150, y - 48, 150 + int((f.getlength(s) + 44) * m), y + 48, 16, fill=GOLD)
        if gut or g < 0.15: cv2.circle(L, (105, y), 30, MINT if m > 0.5 else WHITE, -1, AA); cv2.circle(L, (105, y), 30, MINT if m > 0.5 else GREY, 6, AA)
        if m > 0.5: check(L, 103, y + 1, 36, WHITE, 9, 1.0)
        if gut or g <= 0: lab(172, y, s, 56, INK, da, GOLD if m > 0.9 else PAPER, an="lm")
        elif g < 1: q = g * g * (3 - 2 * g); zy = 450 if n1 != 2 else 715; flug.append((lerp(172 + f.getlength(s) / 2, 845, q), lerp(y, zy, q) - 60 * math.sin(math.pi * q), int(lerp(56, 26, q)), s))
    fest(L)
    for x, y, z, s in flug: rpoly(L, x, y, HEAD(z).getlength(s) + 30, z * 1.6, -6, WHITE, INK, 4); dreh(L, x, y, s, z, INK, -6)
    st = an(tb - 0.1, 0.25)
    if st > 0.02: z = 1.3 - 0.3 * st; rpoly(L, 335, 703, 500 * z, 176 * z, -5, WHITE, MINT, 11); dreh(L, 330, 664, "Kurz, aber", int(68 * z), DG, -5, st); dreh(L, 338, 740, "informativ", int(74 * z), MINT, -5, st)
    gesicht(L, 845, 1058 - int(5 * abs(math.sin(ta * 4))), 98, MINT, "neutral" if ta < tr1 else "froh", -1)
    return L
def f5(L):
    ta = zeit(); lab(540, 215, "Gespräche mit Eltern:", 88, WHITE, 1, DG); lab(540, 325, "Welcher Typ bist du?", 96, GOLD, 1, DG); k = 0 if ta < T(5, "oder") else 1 if ta < T(5, "Was") else int((ta - T(5, "Was")) / 0.4) % 2
    def gleich(L, x, y): [gesicht(L, x - 90 + 90 * j, y + 68, 66, (LEUTE[0], LEUTE[1], MINT)[j], "froh", (1, 1, -1)[j]) for j in range(3)]; blase(L, x - 160, y - 128, x + 90, y - 50, x - 59, WHITE, MINT, 5, 20); lab(x - 35, y - 88, "Haben Sie kurz?", 31, DG, 1, WHITE)
    def mit(L, x, y): rrect(L, x - 105, y - 115, x + 105, y + 95, 16, fill=WHITE, line=INK, th=6); cv2.rectangle(L, (x - 102, y - 112), (x + 102, y - 62), RED, -1); lab(x, y - 88, "Termin", 38, WHITE, 1, RED); lab(x, y + 18, "16:30", 66, INK)
    wahl(L, k, ("Gleich danach", gleich), ("Nur mit Termin", mit), size=58); gesicht(L, 540, 1052 - int(6 * abs(math.sin(ta * 5))), 112, MINT, "froh", -1 if k == 0 else 1)
    return L
F = film({1: f1, 2: f2, 3: f3, 4: f4, 5: f5}, ["ELTERNABEND", "TIPP 1", "WARUM KURZ", "TIPP 2", "UND DU?"],
    {1: [2, 3, 2, 2, 1], 2: [3, 2, 3, 4, 3, 2], 3: [3, 3, 2, 3, 3, 3], 4: [3, 4, 4, 2, 2], 5: [3, 4, 4, 2]}, cover=3.9, boden={2: (1112, BODENH), 3: (1112, BODENH)},
    sfx=[(2, T(2, "Termin"), "mouse-click", 0.25), (3, T(3, "zwei") + 0.2, "switch", 0.2), (4, T(4, "Alles"), "page-turn", 0.28)])
if __name__ == "__main__": los(F)
