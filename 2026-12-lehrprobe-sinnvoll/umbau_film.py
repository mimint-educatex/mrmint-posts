import sys, os
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H_, os.path.join(H_, "..", "tools", "reel_stimme")]
import anim as A
from anim import *
import umbau
def TA(): return A.TA
def swap(alt, neu, size=None):
    for k, x in enumerate(A.TXT):
        if x[2] == alt: A.TXT[k] = (x[0], x[1], neu, HEAD(size) if size else x[3], x[4], x[5])
def kopf(alt, neu, size, y, col=DG, bg=WHITE):  # Ueberschrift ab dem ersten Bild
    A.TXT[:] = [x for x in A.TXT if x[2] != alt]; lab(540, y, neu, size, col, 1, bg=bg, h=True)
def o3(L):  # neuer Einstieg, dunkel
    ta = A.TA; tz = T(3, "zehn"); tm = T(3, "selbst"); bg = DG
    lab(540, 225, "Bis zu 20 Stunden", 112, GOLD, 1, bg=bg, h=True)
    lab(540, 345, "Vorbereitung für", 92, WHITE, 1, bg=bg, h=True)
    lab(540, 450, "EINE Stunde?", 92, WHITE, 1, bg=bg, h=True)
    base = 1000
    n = 5 + 2 * min(max(ta + 0.1, 0) / tz, 1) + 9 * ease((ta - tz) / 1.2); cx = 610
    fperson(L, 300, base - 36, 135, MINT, "neutral" if ta > tz else None)
    clock(L, 905, 665, 95, -90 + (ta + 1) * 260, -60 + (ta + 1) * 22, GOLD, 9)
    for k in range(int(math.ceil(n))):
        f = min(n - k, 1); yy = base - (k + 1) * 22 - (int((1 - f) * 90)); ox = (k * 7 % 5 - 2) * 7
        rrect(L, cx - 160 + ox, yy, cx + 160 + ox, yy + 22, 5, fill=PAPER, line=INK, th=4)
        cv2.line(L, (cx - 120 + ox, yy + 11), (cx + 40 + ox, yy + 11), GREY, 4, AA)
    top = base - int(math.ceil(n)) * 22
    pp = pop(tm - 0.1, 0.5)
    if pp > 0:
        px = 610; py = int(lerp(520, top - 16, pp)); a = -10
        rpoly(L, px, py, 220, 28, a, GOLD, GOLDD, 5)
        cv2.fillPoly(L, [np.array([tr(px, py, a, -110, -14), tr(px, py, a, -110, 14), tr(px, py, a, -155, 0)], np.int32)], PAPER, AA)
    rrect(L, 70, base, 1010, base + 46, 10, fill=MINT); cv2.rectangle(L, (130, base + 46), (168, 1140), MINT, -1); cv2.rectangle(L, (912, base + 46), (950, 1140), MINT, -1)
    return L
def o4(L):
    s4(L); te = T(4, "erwartet"); L[735:1130] = 255
    fperson(L, 540, 960, 125, MINT, "relaxed" if A.TA > te else None)
    if A.TA > te: sparks(L, 540, 847, 78, GOLD, 8, pop(te, 0.3), rot=0.3)
    kopf("Alltag", "Im Alltag? Geht nicht.", 88, 240); return L
def o1(L):
    r = s1(L); tt = T(1, "Trotzdem")
    if A.TA < tt: swap("Lehrprobe", "Realitätsfern", 112)
    else: swap("Lehrprobe", "Trotzdem sinnvoll", 104)
    return r
def o5(L):
    s5(L); kopf("Bestes", "Zeig, was du kannst", 92, 192)
    if A.TA > T(5, "kannst"):
        cv2.rectangle(L, (690, 692), (830, 940), WHITE, -1); fperson(L, 760, 985, 135, MINT, "happy")
    return L
def o7(L): s7(L); kopf("Einmal können", "Später weniger Aufwand", 82, 215); return L
def o10(L):
    s10(L); swap("Und bei dir?", "Sinnvoll oder zu viel?", 90)
    if A.TA > T(10, "Hat") - 0.1: cv2.rectangle(L, (194, 735), (207, 775), MINT, -1); cv2.line(L, (190, 780), (890, 780), WHITE, 8, AA)
    lab(330, 745, "Sinnvoll", 50, WHITE, pop(T(10, "Hat"), 0.45), bg=MINT, h=True); lab(750, 745, "Zu viel", 50, WHITE, pop(T(10, "groß?") - 0.15, 0.45), bg=MINT, h=True)
    return L
F = umbau.Film(A, [3, 4, 1, 5, 7, 10], ["LEHRPROBE", "ALLTAG", "DIE EHRLICHE ANTWORT", "DIE PRÜFER", "WAS BLEIBT", "UND BEI DIR?"], dark={3, 1, 10},
    scenes={3: o3, 4: o4, 1: o1, 5: o5, 7: o7, 10: o10},
    path={3: [(3.4, 1.0, 540, 645), (4.6, 1.28, 600, 800), (6.2, 1.31, 600, 800), (7.1, 1.0, 540, 645)],
          5: [(2.4, 1.0, 540, 645), (3.6, 1.1, 590, 737), (4.6, 1.12, 590, 740), (5.7, 1.0, 540, 645)]},
    zone={3: 510, 5: 262},
    sfx=[(3, T(3, "zehn"), "page-turn", 0.35), (3, T(3, "zwanzig"), "page-turn", 0.35), (4, T(4, "nicht"), "switch", 0.5), (1, T(1, "realitätsfern."), "whoosh", 0.3)])
if __name__ == "__main__": umbau.main(F)
