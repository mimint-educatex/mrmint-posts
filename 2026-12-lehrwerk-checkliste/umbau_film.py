import sys, os
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H_, os.path.join(H_, "..", "tools", "reel_stimme")]
import anim as A
from anim import *
import umbau
from umbau import kopf
def lab(x, y, s, size=38, col=INK, p=1.0, bg=WHITE, h=True, an="mm"):
    if p > 0: A.TXT.append((x, y, s, HEAD(size) if h else BODY(size, "SemiBold"), fade(col, bg, min(p, 1)), an))
def o1(L):
    ta = A.TA; bg = DG
    lab(540, 210, "Schulbuch im", 108, WHITE, 1, bg); lab(540, 325, "Unterrichtsbesuch?", 98, WHITE, 1, bg); lab(540, 465, "Ja.", 160, GOLD, 1, bg)
    for k, (jx, jy, ja) in enumerate([(-18, 12, -7), (16, 6, 6), (0, 0, -1)]): rsheet(L, 285 + jx, 850 + jy, 340, 450, ja, WHITE, INK, lines=(k == 2), lcol=(150, 175, 168))
    pencil(L, 330 + int(70 * math.sin(ta * 5)), 840 + int(24 * math.sin(ta * 10)), -32 + 6 * math.sin(ta * 5), 210)
    cross(L, 285, 850, 190, (ta - T(1, "nicht") + 0.05) / 0.4, 28, REDL)
    b = int(8 * math.sin(ta * 2.6)); ibook(L, 770, 900 + b, 440, 300, MINT)
    p = 1.0; r = 88; cv2.circle(L, (770, 690 + b), r, GOLD, -1, AA); cv2.circle(L, (770, 690 + b), r, GOLDD, 9, AA); check(L, 766, 692 + b, 92, DG, 22, 1.0)
    return L
def o3(L):
    s3(L); kopf(A, "Erlaubt", "Das Buch nutzen? Klar.", 86, 225, DG)
    for w, x in (("Stunde", 310), ("Klasse", 770)):
        p = pop(T(3, w), 0.3)
        if p > 0: check(L, x - 165, 1000, 52, GOLD, 13, p); lab(x + 42, 1000, "zur " + w, 58, WHITE, p, DG)
    return L
def o6(L):
    alt = A.pop; A.pop = lambda t0, d=0.35: 1.0 if t0 <= 0.21 else alt(t0, d)
    s6(L); A.pop = alt; kopf(A, "Lücke", "Selbst machen? Bei Lücken.", 70, 235, DG)
    lab(240, 720, "zu wenig Übungen", 40, DG, pop(T(6, "wenig"), 0.3)); lab(840, 720, "zu große Schritte", 42, DG, pop(T(6, "großen"), 0.3))
    return L
def o10(L):
    S = s10(L.copy()); L[150:1165] = S[175:1190]; A.TXT[:] = [(x[0], x[1] - 25) + tuple(x[2:]) for x in A.TXT]; kopf(A, "Und bei dir?", "Buch oder selbst gemacht?", 72, 235, WHITE)
    lab(225, 1050, "Selbst", 60, WHITE, 1, DG); lab(855, 1050, "Buch", 60, WHITE, 1, DG)
    return L
F = umbau.Film(A, [1, 3, 6, 10], ["REFERENDARIAT", "KEIN TABU", "EIGENE BLÄTTER", "UND BEI DIR?"], dark={1, 10},
    scenes={1: o1, 3: o3, 6: o6, 10: o10},
    path={3: [(0.1, 1.0, 540, 645), (1.2, 1.24, 540, 640), (1.9, 1.27, 540, 640), (2.85, 1.0, 540, 645)]}, zone={3: 300},
    subs={3: [(-0.05, 0.99, ["Das", "Buch", "zu", "nutzen"]), (0.99, 2.39, ["ist", "nicht", "verpönt,"]), (2.39, 4.27, ["auch", "nicht", "im", "Unterrichtsbesuch,"]), (4.27, 5.63, ["es", "muss", "nur", "zur", "Stunde"]), (5.63, 7.46, ["und", "zur", "Klasse", "passen."])]},
    sfx=[(1, T(1, "nicht"), "whip", 0.45), (3, T(3, "verpönt,") + 0.1, "switch", 0.5), (6, T(6, "Grenzen"), "page-turn", 0.4)])
if __name__ == "__main__": umbau.main(F)
