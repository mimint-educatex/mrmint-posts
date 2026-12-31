import sys, os
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H_, os.path.join(H_, "..", "tools", "reel_stimme")]
import anim as A
from anim import *
import umbau
A.label = lambda *a, **k: None
def lab(x, y, s, size=38, col=INK, p=1.0, bg=WHITE, h=True, an="mm"):
    if p > 0: A.TXT.append((x, y, s, HEAD(size) if h else BODY(size, "SemiBold"), fade(col, bg, min(p, 1)), an))
def mit_pop(fn, L, neu):
    alt = A.pop; A.pop = neu(alt); L = fn(L); A.pop = alt; return L
def o1(L):
    ta = A.TA; bg = DG
    lab(540, 215, "Kontrollierst du", 108, WHITE, 1, bg); lab(540, 332, "noch jede Aufgabe?", 100, WHITE, 1, bg); lab(540, 462, "Musst du nicht.", 116, GOLD, 1, bg)
    for k, x in enumerate((205, 540, 875)):
        y = 755 + int(7 * math.sin(ta * 2.6 + k)); heft(L, x, y, 270, 350, (-4, 0, 4)[k], PAPER, nl=5)
        person(L, x, 1085, 78, MINT)
        p = 1.0 if k == 0 else min(max((ta - (0.5, 0.35, 1.15)[k]) / 0.35, 0), 1)
        if p > 0: cv2.circle(L, (x + 75, y + 105), int(66 * min(p * 1.6, 1)), GOLD, -1, AA); cv2.circle(L, (x + 75, y + 105), int(66 * min(p * 1.6, 1)), GOLDD2, 7, AA); check(L, x + 72, y + 107, 72, DG, 17, p)
    return L
def o2(L):
    L = mit_pop(s2, L, lambda alt: lambda t0, d=0.35: 1.0 if t0 <= 1.3 else alt(t0, d))
    if A.TA < T(2, "Lösungen") - 0.2: rrect(L, 790, 590, 980, 830, 14, fill=(240, 249, 247), line=(170, 218, 212), th=5); lab(885, 710, "Lösung", 44, (120, 190, 182), 1, (240, 249, 247))
    lab(540, 215, "Mit Lösung selbst prüfen", 78, DG)
    return L
def picto(L, k, x, cy, col, *a):
    if k == 0:
        rrect(L, x - 42, cy - 54, x + 42, cy + 54, 8, line=col, th=6)
        for q in range(3): cv2.line(L, (x - 24, cy - 26 + q * 26), (x + 24 - (q % 2) * 14, cy - 26 + q * 26), col, 6, AA)
    elif k == 1:
        for d in (-18, 18): cv2.line(L, (x - 44, cy + d), (x + 44, cy + d), col, 14, AA)
    else: check(L, x - 2, cy, 88, col, 14, 1.0)
A.picto = picto
def o4(L):
    L = mit_pop(s4, L, lambda alt: lambda t0, d=0.35: alt(t0 - 2.0, d)); lab(540, 215, "Erst üben, dann Ritual", 84, DG)
    for k, (x, s) in enumerate(((270, "Rechnen"), (540, "Vergleichen"), (810, "Verbessern"))): lab(x, 845, s, 42, WHITE, pop(0.08 + 0.28 * k), (24, 82, 66))
    return L
def o5(L):
    S = np.empty_like(L); S[:] = 255; S = mit_pop(s5, S, lambda alt: lambda t0, d=0.35: 1.0 if t0 <= 0.7 else alt(t0, d)); L[225:1165] = S[160:1100]; lab(540, 205, "Nicht mit jeder Klasse", 84, DG); return L
def o10(L):
    ta = A.TA; bg = DG; lab(540, 225, "Dein bester Trick?", 104, WHITE, 1, bg)
    cv2.circle(L, (540, 660), 290, (30, 94, 77), -1, AA); clock(L, 540, 660, 290, -90 + (ta + 1) * 200, -60 + (ta + 1) * 17, GOLD, 20)
    lab(540, 1060, "Schreib es in die Kommentare", 60, WHITE, 1, bg)
    return L
F = umbau.Film(A, [1, 2, 4, 5, 10], ["ZEIT SPAREN", "SELBSTKONTROLLE", "DER HAKEN DARAN", "EHRLICH", "UND BEI DIR?"], dark={1, 10},
    scenes={1: o1, 2: o2, 4: o4, 5: o5, 10: o10}, cuts={1: (0, 2.16), 10: (0, 1.3)}, endtail=1.0,
    path={2: [(3.3, 1.0, 540, 645), (4.2, 1.52, 740, 730), (5.0, 1.56, 740, 730), (5.7, 1.56, 740, 730)]}, zone={2: 290},
    subs={10: [(-0.05, 1.9, ["Wie", "sparst", "du", "Zeit?"])]},
    sfx=[(1, 0.35, "mouse-click", 0.15), (1, 1.15, "mouse-click", 0.15), (2, T(2, "kontrollieren"), "switch", 0.45)])
if __name__ == "__main__": umbau.main(F)
