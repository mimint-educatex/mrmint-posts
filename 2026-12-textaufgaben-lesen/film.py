# Textaufgaben, Fassung 4: Lena und die Aepfel ziehen sich durch das ganze Video. Bauen: python3 film.py
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "reel_stimme"))
from basis import *
lade()
ROT = (214, 72, 62); KIND = (230, 160, 70); LENA = (150, 120, 190)
def apfel(L, x, y, r, col=ROT):
    x, y, r = int(x), int(y), int(r)
    if r < 7: return
    for s in (-1, 1): cv2.circle(L, (x + int(s * r * 0.36), y), int(r * 0.72), col, -1, AA)
    cv2.ellipse(L, (x, y + int(r * 0.3)), (int(r * 0.72), int(r * 0.6)), 0, 0, 360, col, -1, AA)
    cv2.line(L, (x, y - int(r * 0.45)), (x + int(r * 0.15), y - int(r * 1.05)), INK, max(int(r * 0.14), 3), AA)
    cv2.ellipse(L, (x + int(r * 0.5), y - int(r * 0.85)), (int(r * 0.36), int(r * 0.18)), -25, 0, 360, (70, 150, 90), -1, AA)
AUFG = ("Lena hat 24 Äpfel.", "9 davon verschenkt sie.", "Wie viele hat sie noch?")
def aufgabe(L, x, y, size, lh, bg, z=(0, 0, 0), frage=0.0):
    """Text der Aufgabe; z: Markierung der Zahlen (24, 9), frage: Unterstreichen"""
    f = HEAD(size)
    a = x + f.getlength("Lena hat "); b = f.getlength("24"); g = f.getlength("9")
    for x0, yy, w, p in ((a, y, b, z[0]), (x, y + lh, g, z[1])):
        if p > 0: rrect(L, int(x0 - 8), int(yy - size * 0.58), int(x0 - 8 + (w + 16) * p), int(yy + size * 0.55), 8, fill=GOLD)
    for k, s in enumerate(AUFG): TXT.append((x, y + k * lh, s, f, INK, "lm"))
    if frage > 0: yy = int(y + 2 * lh + size * 0.62); cv2.line(L, (int(x), yy), (int(x + f.getlength(AUFG[2]) * frage), yy), MINT, 13, AA)
def f1(L):
    ta = zeit(); titel("24 − 9? Kein Problem.", "Mit Lena und Äpfeln?", "Nichts geht mehr.", (96, 92, 108))
    tl, tv, tg = T(1, "Aber"), T(1, "verschenkt"), T(1, "geht"); w = ease((ta - tl) / 0.35)
    rrect(L, 70, 520, 1010, 812, 22, fill=PAPER, line=GOLD, th=9)
    if w < 0.5:
        p = 1 - w * 2
        for x0, x1, t0 in ((180, 372, T(1, "Vierund")), (556, 652, T(1, "neun"))):
            q = max(0, 1 - abs(ta - t0 - 0.25) / 0.45)
            if q > 0: rrect(L, x0, 590, x1, 742, 16, fill=fade(GOLD, PAPER, q))
        TXT.append((190, 668, "24 − 9 =", HEAD(150), fade(INK, PAPER, p), "lm"))
        q = an(T(1, "Kein"), 0.2); lab(860, 668, "15" if q else "?", 150, MINT if q else GREY, p * (q or 1), PAPER); plakette(L, 985, 800, 70, q * p, True)
    else:
        aufgabe(L, 120, 590, 68, 80, PAPER)
        for k, (t0, o) in enumerate(((tl + 0.15, 0), (tl + 0.5, 1), (tl + 0.95, 2))): s = TXT[-3 + o]; TXT[-3 + o] = s[:4] + (fade(INK, PAPER, an(t0, 0.25)), s[5])
        ap = T(1, "Äpfel")
        for k in range(3): apfel(L, 795 + k * 74 + (0 if ta < tv else 1800 * max(ta - tv - 0.1 * (2 - k), 0) ** 2), 590, 34 * an(ap - 0.35 + 0.12 * k, 0.2))
    art = "froh" if ta < tl + 0.2 else ("neutral" if ta < tv else "oh" if ta < tg else "sorge")
    h = 16 * abs(math.sin(ta * 6)) if ta < tl else 0; zz = 6 * math.sin(ta * 30) if tv < ta < tg else 0
    gesicht(L, 500 + zz, 1030 - h * 0.6, 150, KIND, art); tisch(L, 40, 1040, 1078)
    blatt(L, 760, 1052, 170, 60, -4, 2, WHITE); stift(L, int(740 + (14 * math.sin(ta * 14) if ta < tl else 0)), 1050, -50, 130)
    for k, (x, y, s) in enumerate(((290, 940, 110), (705, 900, 130), (180, 1010, 80), (900, 980, 90))):
        p = an(tv + 0.25 * k, 0.25)
        if p > 0.02: dreh(L, x, y - 12 * math.sin(ta * 3 + k), "?", int(s * p) + 10, GOLD, 14 * math.sin(ta * 2 + k), p)
    return L
def f2(L):
    ta = zeit(); tafel(L, "Was klappt, was nicht?", 92); tl, tr_ = T(2, "Lesen"), T(2, "Rechnen")
    a = an(tl - 0.1, 0.25); b = an(tr_ - 0.1, 0.25)
    for x, on, c in ((285, a, (250, 214, 208)), (795, b, (200, 234, 222))): rrect(L, x - 225, 350, x + 225, 850, 28, fill=fade(c, WHITE, on), line=INK, th=6)
    # Buch, dessen Buchstaben tanzen
    cv2.fillPoly(L, [np.array([(285, 420), (105, 395), (105, 610), (285, 640)], np.int32)], WHITE, AA); cv2.fillPoly(L, [np.array([(285, 420), (465, 395), (465, 610), (285, 640)], np.int32)], WHITE, AA)
    for pp in ([(285, 420), (105, 395), (105, 610), (285, 640)], [(285, 420), (465, 395), (465, 610), (285, 640)]): cv2.polylines(L, [np.array(pp, np.int32)], True, INK, 6, AA)
    for k, ch in enumerate("Lena24ÄpfelTxt?"):
        w = 0.4 + a; x = 140 + (k % 3) * 52 + (180 if k > 7 else 0) - (0 if k < 8 else 0); y = 460 + (k % 8) // 3 * 56
        dreh(L, x + 7 * w * math.sin(ta * 5 + k * 2), y + 8 * w * math.cos(ta * 4 + k), ch, 46, INK, 18 * w * math.sin(ta * 4 + k))
    lab(285, 725, "Lesen", 88, INK, 1, fade((250, 214, 208), WHITE, a))
    # Taschenrechner
    rrect(L, 690, 385, 900, 655, 18, fill=DG, line=INK, th=6); rrect(L, 712, 408, 878, 470, 8, fill=(200, 226, 215)); lab(870, 440, "15", 50, DG, 1, (200, 226, 215), an="rm")
    for k in range(9):
        x, y = 722 + (k % 3) * 53, 490 + (k // 3) * 53; rrect(L, x, y, x + 40, y + 40, 8, fill=GOLD if int(ta * 7) % 9 == k else WHITE)
    lab(795, 725, "Rechnen", 88, INK, 1, fade((200, 234, 222), WHITE, b))
    pille(L, 130, 800, 440, 888, "hakt oft", 60, a, RED); pille(L, 640, 800, 950, 888, "klappt", 60, b, MINT)
    gesicht(L, 540, 1045, 122, KIND, "sorge" if ta < tr_ else "neutral", -1 if ta < tr_ else 1); 
    return L
def zettel(L):
    rrect(L, 62, 352, 1032, 832, 20, fill=(190, 215, 207)); rrect(L, 48, 340, 1018, 820, 20, fill=PAPER, line=INK, th=7)
def f3(L):
    ta = zeit(); tafel(L, "1. Was ist gesucht?", 92); tf, tu, tw, tz, tm = (T(3, s) for s in ("Frage", "unterstreichen", "wichtigen", "Zahlen", "So"))
    zettel(L); fr = min(max((ta - tf) / (tu + 0.6 - tf), 0), 1); z1 = min(max((ta - tw) / 0.35, 0), 1); z2 = min(max((ta - tz - 0.15) / 0.35, 0), 1)
    f = HEAD(78); x, y, lh = 96, 440, 140; hg = an(T(3, "gesucht") - 0.1, 0.25)
    if hg > 0.02: rrect(L, x - 14, y + 2 * lh - 52, int(x - 14 + (f.getlength(AUFG[2]) + 28) * hg), y + 2 * lh + 40, 12, fill=TINT)
    aufgabe(L, x, y, 78, lh, PAPER, (z1, z2), fr)
    # Stift zeigt, was gerade passiert
    fx = x + f.getlength(AUFG[2]) * fr; a = x + f.getlength("Lena hat ")
    P = [(-0.5, 640, 880), (tf - 0.4, 500, 800), (tf - 0.15, 160, 770), (tf, x, y + 2 * lh + 55), (tu + 0.6, x + f.getlength(AUFG[2]), y + 2 * lh + 55), (tw - 0.02, a, y + 20), (tw + 0.35, a + 110, y + 20), (tz + 0.12, x, y + lh + 20), (tz + 0.5, x + 56, y + lh + 20), (tm + 0.6, 1250, 700)]
    px, py = P[-1][1:]
    for p, q in zip(P, P[1:]):
        if p[0] <= ta < q[0]: u = ease((ta - p[0]) / (q[0] - p[0])) if q[0] != tu + 0.6 else (ta - p[0]) / (q[0] - p[0]); px, py = lerp(p[1], q[1], u), lerp(p[2], q[2], u); break
    fest(L); m = an(tw - 0.2, 0.2)
    gesicht(L, 300, 1030, 150, KIND, "neutral" if ta < tu else "froh", 1)
    stift(L, int(px), int(py), 48, 135, GOLD if m > 0.5 else MINT)
    p1, p2 = an(tu + 0.55, 0.25), an(tz - 0.05, 0.25); jg = ta > T(3, "gesucht") - 0.1
    if p1 > 0.02: pille(L, 470, 868, 1010, 962, "Was ist gesucht?", 56 + (int(5 * abs(math.sin(ta * 7))) if jg else 0), p1, DG if jg else MINT)
    if p2 > 0.02: pille(L, 470, 992, 1010, 1086, "Was ist gegeben?", 56, p2, GOLD, DG)
    return L
def f4(L):
    ta = zeit(); tafel(L, "2. Selbst erzählen", 92); te, tb, tg = T(4, "eigenen"), T(4, "merkst"), T(4, "verstanden")
    sprech(L, 60, 350, 1020, 748, 300, [], 60)
    if 1:
        lab(540, 415, "„Lena hat 24 Äpfel und", 70, DG, an(0.2, 0.25)); lab(540, 500, "gibt 9 weg. Also hat sie", 70, DG, an(te - 0.5, 0.25)); lab(540, 585, "am Ende weniger.“", 70, MINT, an(te + 0.7, 0.25))
        for k in range(24):  # 24 Aepfel, 9 gehen weg, 15 bleiben
            q = min(max((ta - te - 0.1 - 0.06 * (23 - k)) / 0.45, 0), 1) if k > 14 else 0; apfel(L, 200 + (k // 2) * 62 + 260 * q * q, 662 + (k % 2) * 48 - 50 * math.sin(math.pi * q), 20 * (1 - q) * an(0.03 * k - 0.4, 0.2))
    gesicht(L, 290, 1030 - int(7 * abs(math.sin(ta * 5))), 150, KIND, "froh", 1)
    gesicht(L, 590, 1038, 135, LENA, "neutral" if ta < tb else "froh", -1)
    # Rechner wartet
    x = 880; w = an(tb, 0.3); g = an(tg + 0.2, 0.25); rrect(L, x - 95, 850, x + 95, 1112, 16, fill=DG, line=INK, th=6); rrect(L, x - 75, 872, x + 75, 930, 8, fill=(200, 226, 215)); lab(x, 902, "zZz" if g < 0.5 else "24 − 9", 44, DG, 1, (200, 226, 215))
    for k in range(9): xx, yy = x - 72 + (k % 3) * 52, 948 + (k // 3) * 50; rrect(L, xx, yy, xx + 40, yy + 38, 8, fill=WHITE if g < 0.5 else GOLD)
    if w > 0.02: pille(L, 715, 762, 1040, 838, "Verstanden!", 46, an(tg, 0.25), GOLD, DG)
    return L
def wackel(L, x0, y0, x1, y1, fill):
    """von Hand gezeichnetes Rechteck"""
    P = []
    for (ax, ay), (bx, by) in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        n = max(int(math.dist((ax, ay), (bx, by)) / 45), 1)
        for k in range(n): u = k / n; P.append((lerp(ax, bx, u) + 5 * math.sin(ax + 2.1 * k), lerp(ay, by, u) + 5 * math.sin(ay + 1.7 * k)))
    cv2.fillPoly(L, [np.array(P, np.int32)], fill, AA); cv2.polylines(L, [np.array(P, np.int32)], True, INK, 7, AA)
def f5(L):
    ta = zeit(); tafel(L, "3. Skizze mit Zahlen", 92); ts, tz, tm = T(5, "schön"), T(5, "Zahlen"), T(5, "stimmen"); zettel(L); u = ease((ta + 0.3) / 0.8); v = an(0.45, 0.35)
    x0, x1 = 110, 956; xm = x0 + (x1 - x0) * 15 / 24
    if u > 0.03: wackel(L, x0, 520, max(int(lerp(x0, x1, u)), x0 + 40), 650, (170, 220, 208))
    if v > 0.03: wackel(L, int(lerp(x1 - 5, xm, v)), 520, x1, 650, (246, 190, 180)); lab(int((x0 + xm) / 2), 586, "bleibt", 60, DG, v, (170, 220, 208)); lab(int((xm + x1) / 2), 586, "weg", 60, RED, v, (246, 190, 180))
    def mass(a, b, y, z, col, p):
        if p <= 0.02: return
        c = (a + b) / 2; h = (b - a) / 2 * p; arrow(L, (c, y), (c - h, y), col, 8, 26); arrow(L, (c, y), (c + h, y), col, 8, 26); rrect(L, int(c - 62), y - 46, int(c + 62), y + 46, 14, fill=(GOLD if ta > tm - 0.1 else PAPER) if z == "?" else HELLGOLD if p > 0.9 else PAPER); lab(int(c), y, z, 84, col, p, PAPER)
    mass(x0, x1, 446, "24", INK, an(tz - 0.1, 0.25)); mass(x0, xm - 8, 734, "?", MINT, an(tz + 0.35, 0.25)); mass(xm + 8, x1, 734, "9", RED, an(tz + 0.15, 0.25))
    gesicht(L, 170, 1035, 140, KIND, "froh", 1); px = lerp(x0, x1, u); stift(L, int(px if ta < 0.5 else 305 + 8 * math.sin(ta * 6)), int(655 if ta < 0.5 else 985), 48, 105)
    pille(L, 430, 870, 1010, 970, "Schön? Egal.", 62, an(ts - 0.1, 0.25), GREYL, INK); pille(L, 430, 990, 1010, 1096, "So siehst du, was gesucht ist", 38, an(tm - 0.15, 0.25), MINT)
    return L
def f6(L):
    ta = zeit(); lab(540, 215, "Woran hakt es", 104, WHITE, 1, DG); lab(540, 325, "bei deiner Klasse?", 100, GOLD, 1, DG); k = 0 if ta < T(6, "oder") else 1
    def lesen(L, x, y):
        for sg in (-1, 1): q = np.array([(x, y - 80), (x + sg * 140, y - 100), (x + sg * 140, y + 70), (x, y + 92)], np.int32); cv2.fillPoly(L, [q], WHITE, AA); cv2.polylines(L, [q], True, INK, 6, AA); [cv2.line(L, (x + sg * 25, y - 45 + 36 * j), (x + sg * 115, y - 55 + 36 * j), GREY, 8, AA) for j in range(3)]
    def rechnen(L, x, y): rrect(L, x - 85, y - 115, x + 85, y + 95, 16, fill=DG, line=INK, th=6); rrect(L, x - 66, y - 96, x + 66, y - 44, 8, fill=(200, 226, 215)); lab(x + 58, y - 69, "15", 44, DG, 1, (200, 226, 215), an="rm"); [rrect(L, x - 64 + 45 * (j % 3), y - 28 + 40 * (j // 3), x - 30 + 45 * (j % 3), y + 2 + 40 * (j // 3), 6, fill=WHITE) for j in range(9)]
    wahl(L, k, ("Lesen", lesen), ("Rechnen", rechnen)); gesicht(L, 455, 1052 - int(9 * abs(math.sin(ta * 5))), 108, KIND, "froh", -1 if k == 0 else 1); gesicht(L, 625, 1052 - int(9 * abs(math.sin(ta * 5 + 1))), 108, LENA, "froh", -1 if k == 0 else 1)
    return L
F = film({1: f1, 2: f2, 3: f3, 4: f4, 5: f5, 6: f6}, ["TEXTAUFGABEN", "DAS PROBLEM", "TIPP 1", "TIPP 2", "TIPP 3", "UND BEI DIR?"],
    {1: [3, 2, 3, 2, 3], 2: [5, 3], 3: [2, 3, 3, 1, 3, 3], 4: [3, 3, 1, 4, 4], 5: [3, 4, 3, 2], 6: [2, 2, 2, 1, 2]}, cover=5.5,
    sfx=[(1, T(1, "geht"), "switch", 0.25), (3, T(3, "wichtigen"), "whip", 0.2), (5, T(5, "stimmen"), "mouse-click", 0.25)])
if __name__ == "__main__": los(F)
