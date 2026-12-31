# Lehrwerk, Fassung 4: warum das Buch oft reicht, wann eigene Blaetter lohnen. Bauen: python3 film.py
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "reel_stimme"))
from basis import *
lade()
KIND = (230, 160, 70)
def f1(L):
    ta = zeit(); tj, tm, tn = T(1, "jedes"), T(1, "Muss", 2), T(1, "nicht"); titel("Jedes Blatt im Referendariat", "selbst machen?", "Muss es nicht!" if ta > tm + 0.1 else "Wirklich jedes?", (90, 112, 118), (205, 312, 435))
    weg = max(ta - tn, 0)
    # Lampe und Uhr
    clock(L, 905, 640, 88, -90 + (ta + 0.3) * 260, 300 + (ta + 0.3) * 21, GOLD, 11)
    n = 5 + int(max(ta, 0) * 4.6)
    for s, x0 in ((0, 215), (1, 800)):
        for k in range(min(n - 3 * s, 24)):
            dx = (k * 37 % 21) - 10; q = max(weg - 0.012 * (23 - k), 0); d = -1 if s == 0 else 1
            x = x0 + dx + d * 1500 * q * q; y = 1058 - k * 14 - 260 * q
            if -200 < x < 1280: blatt(L, x, y, 250, 18, (k * 53 % 7) - 3 + d * 160 * q, 0, WHITE if k % 5 else HELLGOLD)
    buch_p = ease((ta - tn - 0.1) / 0.3)
    if buch_p > 0.8: sparks(L, 510, 690, 158 + int(6 * math.sin(ta * 9)), GOLD, 10, 1.0, ta * 0.6)
    art = "muede" if ta < tm else "oh" if ta < tn else "froh"; gesicht(L, 510, 1015 + (int(5 * min(max(ta, 0) / 4, 1)) if ta < tn else -int(12 * abs(math.sin(ta * 7)))), 165, MINT, art)
    tisch(L, 40, 1040, 1078)
    if ta < tn:
        blatt(L, 510, 1050, 200, 60, 2, 2, WHITE); stift(L, int(500 + 60 * math.sin(ta * 9)), int(1048 + 5 * math.sin(ta * 21)), -28, 130)
        if ta > 0.9:
            for k, (x, y) in enumerate(((300, 560), (365, 640), (690, 545))):
                q = ((ta - 0.9) * 0.9 + k * 0.33) % 1; blatt(L, x + 40 * math.sin(ta * 3 + k), 585 + 265 * q, 96, 124, 20 * math.sin(ta * 4 + k), 4, HELLGOLD)
    if buch_p > 0.02: s = buch_p * (1 + 0.15 * math.sin(math.pi * buch_p)); buch(L, 510, 690, 250 * s, 190 * s, MINT, "Buch" if buch_p > 0.8 else None, 66)
    return L
def f2(L):
    ta = zeit(); tafel(L, "Wofür ist das Buch gemacht?", 80); W = (("Klassenstufe", T(2, "Klassenstufe")), ("Bundesland", T(2, "Bundesland")), ("Bildungsplan", T(2, "Bildungsplan")))
    n = sum(ta > t for _, t in W); b = int(7 * math.sin(ta * 3))
    if n == 3: sparks(L, 275, 590 + b, 225, GOLDD, 12, an(W[2][1], 0.3), ta * 0.5)
    buch(L, 275, 590 + b, 340, 430, MINT); lab(295, 520 + b, "Mathe", 78, WHITE, 1, MINT); lab(295, 605 + b, "Schulbuch", 48, HELLGOLD, 1, MINT)
    q = an(T(2, "Idealfall") - 0.1, 0.25)
    if q > 0.02: pille(L, 125, 690 + b, 440, 772 + b, "im Idealfall", 44, q, HELLGOLD, DG)
    for k, (s, t0) in enumerate(W):
        y = 440 + k * 155; p = an(t0 - 0.1, 0.25); rrect(L, 510, y - 62, 1030, y + 62, 26, fill=fade(WHITE, (232, 244, 240), p), line=fade(MINT, (190, 212, 205), p), th=7)
        lab(545, y + 2, s, 58, DG, max(p, 0.28), fade(WHITE, (232, 244, 240), p), an="lm"); plakette(L, 985, y - 30, 50, an(t0 + 0.15, 0.25), True)
        if 0.05 < p < 1: arrow(L, (455, 590), (lerp(455, 505, p), lerp(590, y, p)), GOLDD, 9, 26)
    gesicht(L, 275, 1034 - int(5 * abs(math.sin(ta * 3))), 140, MINT, "neutral" if n < 2 else "froh", 1)
    for k, x in enumerate((640, 780, 920)): gesicht(L, x, 1050 - int(5 * abs(math.sin(ta * 4 + k))), 112, KINDER[k], "froh" if n > k else "neutral", -1)
    return L
def f5(L):
    ta = zeit(); tafel(L, "Beides, je nach Stunde", 90); D = (("Mo", 1), ("Di", 0), ("Mi", 1), ("Do", 1), ("Fr", 0)); e = z = 0
    for k, (s, eig) in enumerate(D):
        x = 134 + k * 203; rrect(L, x - 92, 350, x + 92, 780, 18, fill=WHITE, line=INK, th=6); lab(x, 400, s, 62, DG)
        t0 = T(5, "viel") - 0.35 + 0.3 * e if eig else T(5, "nicht") - 0.05 + 0.35 * z
        if eig: e += 1
        else: z += 1
        p = an(t0, 0.25)
        if p <= 0.02: continue
        d = 1 + 0.2 * math.sin(math.pi * p)
        if eig: blatt(L, x, 560, 120 * d * p, 160 * d * p, -5, 4, HELLGOLD); lab(x, 712, "selbst", 48, GOLDD, p)
        else: buch(L, x, 560, 128 * d * p, 160 * d * p, MINT); lab(x, 712, "Buch", 48, MINT, p)
    gesicht(L, 540, 1016 - int(6 * abs(math.sin(ta * 4))), 165, MINT, "neutral" if ta < T(5, "selbst") else "froh"); tisch(L, 250, 830, 1078)
    blatt(L, 375, 1050, 150, 60, -4, 2, HELLGOLD); buch(L, 715, 1046, 150, 66, MINT)
    return L
def f3(L):
    ta = zeit(); tafel(L, "Auch im Unterrichtsbesuch?", 82); ts, tk, tu, tv = T(3, "Stunde"), 99, T(3, "Unterrichtsbesuch"), T(3, "verpönt")
    j = an(tv - 0.15, 0.25)
    # Buch in der Mitte wird zum Star
    b = int(8 * math.sin(ta * 3)); 
    if j > 0.02: sparks(L, 540, 530 + b, 180, GOLDD, 12, j, ta * 0.4)
    buch(L, 540, 530 + b, 360, 270, MINT, None); lab(562, 500 + b, "Mathe", 74, WHITE, 1, MINT); lab(562, 578 + b, "Schulbuch", 46, HELLGOLD, 1, MINT)
    plakette(L, 735, 425 + b, 66, j, True)
    pille(L, 230, 700, 850, 812, "passt zur Stunde", 64, an(ts - 0.1, 0.25), DG)
    gesicht(L, 170, 1030, 150, MINT, "sorge" if ta < tv else "froh", 1)
    e = ease((ta + 0.15) / 0.7); o = int((1 - e) * 700)
    for k, x in enumerate((560, 740, 920)):
        gesicht(L, x + o, 1016 - int(5 * abs(math.sin(ta * 3 + k))), 112, LEUTE[(0, 4, 3)[k]], "neutral" if ta < tv + 0.12 * k else "froh", -1)
    tisch(L, 450 + o, 1030 + o, 1066, 58); lab(740 + o, 1096, "Besuch", 42, WHITE, 1, HOLZ)
    for k, x in enumerate((545, 725, 905)): blatt(L, x + o, 1042, 86, 48, -4, 2, WHITE); stift(L, int(x + o + 24 + 8 * math.sin(ta * 11 + k)), int(1040 + 5 * math.sin(ta * 17 + k)), -55, 80)
    return L
def f4(L):
    ta = zeit(); tafel(L, "Wann lohnt sich Selbermachen?", 74); tw, tg = T(4, "wenig"), T(4, "große"); tb = T(4, "Buch")
    a = an(tw - 0.35, 0.3); b = an(tg - 0.35, 0.3)
    # links: Buch mit zwei Aufgaben, eigenes Blatt ergaenzt
    rrect(L, 50, 345, 1030, 660, 22, fill=WHITE, line=INK if a < 0.5 else MINT, th=7)
    buch(L, 190, 500, 220, 260, MINT, "Buch", 60)
    for k in range(8):
        x, y = 385 + (k % 4) * 84, 440 + (k // 4) * 104; im = k < 2; p = 1.0 if im else an(tw + 0.05 + 0.09 * k, 0.2)
        rrect(L, x - 34, y - 38, x + 34, y + 38, 10, line=GREYL, fill=(240, 244, 243), th=4)
        if p > 0.05: rrect(L, x - int(34 * p), y - int(38 * p), x + int(34 * p), y + int(38 * p), 10, fill=(200, 234, 222) if im else HELLGOLD, line=INK, th=5); lab(x, y + 2, str(k + 1), 50, INK, p, HELLGOLD)
    p = an(tw - 0.1, 0.25)
    lab(870, 440, "zu wenig", 60, RED if a > 0.5 else GREY, 0.35 + 0.65 * a); lab(870, 508, "Übungen", 60, RED if a > 0.5 else GREY, 0.35 + 0.65 * a)
    if a > 0.5: pille(L, 700, 560, 1006, 644, "+ eigenes Blatt", 38, an(T(4, "Übungen") + 0.1, 0.25), GOLD, DG)
    # rechts unten: Treppe mit zu grossen Stufen, eigene Zwischenstufen
    rrect(L, 50, 685, 1030, 1112, 22, fill=WHITE, line=INK if b < 0.5 else MINT, th=7)
    z = an(T(4, "Schritte") - 0.25, 0.35)
    for k, (x, h) in enumerate(((330, 105), (500, 210), )):
        rrect(L, x, 1108 - h, x + 170, 1108, 4, fill=MINT, line=INK, th=5)
    rrect(L, 100, 1090, 330, 1108, 4, fill=MINT, line=INK, th=5)
    if z > 0.02:
        for x, y0, h in ((250, 1090, 58), (420, 1003, 52)): rrect(L, x, int(y0 - h * z), x + 80, y0, 4, fill=GOLD, line=INK, th=5)
    P = [(T(4, "große") - 0.1, 175, 1090), (T(4, "Schritte") - 0.12, 175, 1090), (T(4, "Schritte") + 0.05, 290, 1032), (T(4, "Schritte") + 0.2, 385, 1003), (T(4, "Schritte") + 0.35, 460, 951), (T(4, "Schritte") + 0.52, 585, 898)]
    px, py = (175, 1090) if ta < P[0][0] else P[-1][1:]
    for u, v in zip(P, P[1:]):
        if u[0] <= ta < v[0]: q = (ta - u[0]) / (v[0] - u[0]); px = lerp(u[1], v[1], q); py = lerp(u[2], v[2], q) - (24 * math.sin(math.pi * q) if u[1] != v[1] else 0)
    hop = 26 * abs(math.sin(ta * 6)) if ta < P[1][0] and b < 0.5 else 0
    gesicht(L, px, py - 50 - hop, 90, KIND, "sorge" if ta < P[1][0] else "froh", 1)
    lab(850, 790, "zu große", 60, RED if b > 0.5 else GREY, 0.35 + 0.65 * b); lab(850, 858, "Schritte", 60, RED if b > 0.5 else GREY, 0.35 + 0.65 * b)
    if b > 0.5: pille(L, 695, 920, 1005, 1008, "+ eigenes Blatt", 38, z, GOLD, DG)
    if ta < tw - 0.3:  # Lupe sucht die Luecken im Buch
        q = max(ta, 0); lens(L, int(420 + 190 * math.sin(q * 1.7)), int(690 + 200 * math.sin(q * 2.3)), 78)
    return L
def f6(L):
    ta = zeit(); lab(540, 215, "Und du?", 110, WHITE, 1, DG); k = 0 if ta < T(6, "oder") else 1
    lab(540, 325, "Buch oder selbst gemacht?", 74, GOLD, 1, DG)
    for j, x in enumerate((290, 790)):
        on = j == k; s = 1.0 + (0.05 * abs(math.sin(ta * 5)) if on else 0); w, h = int(215 * s), int(212 * s); c = GOLD if on else BODEND
        rrect(L, x - w, 640 - h, x + w, 640 + h, 34, fill=c, line=GOLD, th=8)
        if j == 0: buch(L, x, 595, 210, 240, MINT)
        else: blatt(L, x, 600, 200, 250, 4, 5, WHITE); stift(L, int(x + 40 + 12 * math.sin(ta * 9)), 660, -50, 170)
        lab(x, 790, ("Buch", "Selbst")[j], 72, DG if on else WHITE, 1, c)
    gesicht(L, 540, 1050 - int(6 * abs(math.sin(ta * 5))), 115, MINT, "froh", -1 if k == 0 else 1)
    return L
F = film({1: f1, 2: f2, 3: f3, 4: f4, 5: f5, 6: f6}, ["REFERENDARIAT", "WARUM DAS BUCH?", "UNTERRICHTSBESUCH", "EIGENE BLÄTTER", "BEI MIR", "UND DU?"],
    {1: [2, 4, 2, 4, 3], 2: [2, 3, 2, 2, 2, 3, 1], 3: [3, 4, 2, 3], 4: [4, 3, 3, 3, 4], 5: [5, 2, 3], 6: [2, 1, 2, 2]}, cover=5.65,
    sfx=[(1, T(1, "nicht"), "whoosh", 0.25), (2, T(2, "Bildungsplan"), "mouse-click", 0.22), (4, T(4, "wenig"), "mouse-click", 0.22)])
if __name__ == "__main__": los(F)
