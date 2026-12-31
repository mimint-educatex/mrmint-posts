import sys, os
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H_, os.path.join(H_, "..", "tools", "reel_stimme")]
import anim as A
from anim import *
import umbau
from umbau import kopf
A.plabel = lambda *a, **k: None
_cross = A.cross
A.cross = lambda L, cx, cy, s, p, th=14, col=RED: _cross(L, cx, cy, 112 if s == 150 else s, p, th, col)
def mini(L, cx, cy, a):  # Aepfel statt Muenzen
    def draw(Z):
        person(Z, cx - 320, cy + 60, 100, DG); person(Z, cx + 320, cy + 60, 100, MINT)
        for k in range(3):
            q = ease((A.TA - T(7, "erzählen") - 0.9 - 0.4 * k) / 0.5); x = int(lerp(cx - 200 + 74 * k, cx + 60 + 74 * k, q)); y = int(cy + 80 - 110 * math.sin(math.pi * q))
            cv2.circle(Z, (x - 11, y), 25, RED, -1, AA); cv2.circle(Z, (x + 11, y), 25, RED, -1, AA); cv2.line(Z, (x, y - 18), (x + 7, y - 42), (90, 60, 30), 7, AA); cv2.ellipse(Z, (x + 20, y - 36), (14, 7), -25, 0, 360, MINT, -1, AA)
    return blend(L, draw, a)
A.mini = mini
def lab(x, y, s, size=38, col=INK, p=1.0, bg=WHITE, h=False, an="mm"):
    if p > 0: A.TXT.append((x, y, s, HEAD(size) if h else BODY(size, "SemiBold"), fade(col, bg, min(p, 1)), an))
def o1(L):
    ta = A.TA; bg = DG; t0 = T(1, "Viele"); tl = T(1, "Leseaufgaben")
    lab(540, 210, "Rechnen klappt.", 108, WHITE, 1, bg, True); lab(540, 325, "Textaufgabe nicht.", 104, WHITE, 1, bg, True); lab(540, 450, "Warum?", 124, GOLD, 1, bg, True)
    b1 = int(6 * math.sin(ta * 2.6)); b2 = int(7 * math.sin(ta * 2.2 + 1))
    rrect(L, 90, 550 + b1, 990, 710 + b1, 26, fill=PAPER, line=MINT, th=9)
    lab(150, 632 + b1, "24 - 9 = 15", 92, DG, 1, PAPER, True, "lm"); check(L, 890, 632 + b1, 84, MINT, 20, 1.0)
    q = ease((ta - tl) / 0.4)
    rrect(L, 90, 760 + b2, 990, 1120 + b2, 26, fill=PAPER, line=fade(GOLD, (190, 200, 197), q), th=9 + int(7 * q))
    for k, s in enumerate(["Lena hat 24 Äpfel.", "Sie ist 11 Jahre alt.", "Sie gibt 9 Äpfel ab. ..."]):
        lab(150, 835 + k * 100 + b2, s, 62, INK, 1 - 0.88 * q, PAPER, False, "lm")
    if q > 0: lab(540, 940 + b2, "LESEN", int(200 * (0.75 + 0.25 * back((ta - tl) / 0.4))), DG, q, PAPER, True)
    else: lab(890, 940 + b2, "?", int(200 + 14 * math.sin(ta * 6)), RED, 1, PAPER, True)
    return L
def o2(L):
    ta = A.TA; lab(540, 205, "Schnell abgestempelt", 88, DG, 1, h=True)
    px, py = 540, 330; th = 4 * math.sin(ta * 2.6)
    cv2.line(L, (px, 262), (px, py), DG, 8, AA)
    for sx in (-240, 240):
        a = tr(px, py, th, sx, 170); cv2.line(L, (px, py), (int(a[0]), int(a[1])), DG, 7, AA)
    pts = np.array([tr(px, py, th, x, y) for x, y in rpts(-430, 160, 430, 640, 50)], np.int32)
    cv2.fillPoly(L, [pts], (222, 242, 238), AA); cv2.polylines(L, [pts], True, DG, 12, AA); cv2.circle(L, (px, py), 19, GOLD, -1, AA)
    for s, y in (("Kann nicht", 310), ("rechnen", 475)):
        c = tr(px, py, th, 0, y); L = rtext(L, s, HEAD(140), DG, c[0], c[1], th)
    p = ease((ta - T(2, "nicht") + 0.05) / 0.4)
    if p > 0:
        a = tr(px, py, th, -390, 560); b = tr(px, py, th, -390 + 780 * p, 560 - 340 * p); cv2.line(L, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), RED, 26, AA)
    return L
def o6(L):
    ta = A.TA; rrect(L, 70, 165, 1010, 1130, 26, fill=WHITE, line=INK, th=6)
    lab(540, 262, "1. Frage zuerst", 100, DG, 1, h=True); cv2.line(L, (130, 340), (950, 340), GREYL, 4, AA)
    f = BODY(66, "Medium"); X = 135; ys = [440, 560, 680, 890]; rows = ["Lena hat 24 Äpfel.", "Sie ist 11 Jahre alt.", "Sie gibt 9 Äpfel ab.", "Wie viele Äpfel bleiben?"]
    pf = ease((ta - T(6, "Frage")) / 0.4); qw = int(f.getlength(rows[3]))
    if pf > 0: rrect(L, X - 22, 838, X - 22 + int((qw + 44) * pf), 942, 18, fill=(255, 240, 190))
    pu = ease((ta - T(6, "unterstreichen,")) / 0.8)
    if pu > 0: cv2.line(L, (X, 950), (X + int(qw * pu), 950), GOLDD, 14, AA)
    if 0 < pu < 1: marker(L, X + qw * pu, 962, 40)
    for y, s in zip(ys, rows): A.TXT.append((X, y, s, f, INK, "lm"))
    for k, (row, pre, num) in enumerate([(0, "Lena hat ", "24"), (2, "Sie gibt ", "9")]):
        q = ease((ta - T(6, "Zahlen") - 0.4 * k) / 0.4)
        if q > 0:
            cx = X + f.getlength(pre) + f.getlength(num) / 2; cv2.ellipse(L, (int(cx), ys[row] + 2), (int(f.getlength(num) / 2 + 15), 46), 0, -100, -100 + 360 * q, MINT, 10, AA)
    q = ease((ta - T(6, "markieren.") - 0.45) / 0.3)
    if q > 0:
        x0 = X + f.getlength("Sie ist ") + 8; w = f.getlength("11"); cv2.line(L, (int(x0 - 10), 588), (int(x0 - 10 + (w + 20) * q), int(588 - 54 * q)), RED, 12, AA)
        lab(955, 562, "egal", 50, RED, q, h=True, an="rm")
    return L
def o7(L):
    S = np.empty_like(L); S[:] = 255; S = s7(S); L[220:1165] = S[150:1095]; A.TXT[:] = [(x[0], x[1] + 70) + tuple(x[2:]) for x in A.TXT]
    lab(540, 190, "2. Selbst erzählen", 82, DG, 1, h=True)
    return L
def o8(L):
    S = np.empty_like(L); S[:] = 255; S = s8(S); L[240:1140] = S[150:1050]; L[1136:1142, 100:980] = INK
    A.TXT[:] = [(x[0], x[1] + 90) + tuple(x[2:]) for x in A.TXT]
    lab(540, 190, "3. Gute Skizze", 86, DG, 1, h=True)
    p = pop(T(8, "Qualität:") + 0.3, 0.3); lab(540, 590, "mit Maßen", 60, DG, p, bg=(214, 240, 236), h=True)
    p = pop(T(8, "zeichnen") + 0.2, 0.3); lab(540, 772, "einfach drauflos", 54, RED, p, h=True)
    return L
def o10(L):
    L = s10(L); A.TXT[:] = [x for x in A.TXT if x[2] != "Und bei dir?"]; lab(540, 215, "Was hilft bei dir?", 106, WHITE, 1, DG, True); return L
F = umbau.Film(A, [1, 2, 6, 7, 8, 10], ["MAL ZUGESPITZT", "DAS ETIKETT", "TIPP 1", "TIPP 2", "TIPP 3", "UND BEI DIR?"], dark={1, 10},
    scenes={1: o1, 2: o2, 6: o6, 7: o7, 8: o8, 10: o10}, cuts={1: (2.22, 6.48), 6: (0, 6.75)},
    path={8: [(1.7, 1.0, 540, 645), (2.5, 1.12, 560, 1165), (3.2, 1.14, 560, 1165), (4.0, 1.0, 540, 645)]}, zone={8: 258},
    sfx=[(2, T(2, "nicht") + 0.05, "whip", 0.45), (6, T(6, "Zahlen"), "mouse-click", 0.35), (6, T(6, "Zahlen") + 0.4, "mouse-click", 0.35), (8, T(8, "noch"), "whip", 0.4)])
if __name__ == "__main__": umbau.main(F)
