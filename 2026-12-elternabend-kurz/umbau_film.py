import sys, os
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H_, os.path.join(H_, "..", "tools", "reel_stimme")]
import anim as A
from anim import *
import umbau
from umbau import kopf
_T = A.T; A.T = lambda i, w: -1.0 if (i, w) == (3, "müde") else _T(i, w)
_hg = A.hourglass; A.hourglass = lambda L, cx, cy, h, w, lv: _hg(L, cx + 80, cy, h, w, lv)
A.cam = lambda i, ta: (1.0, 540, 675)
def lab(x, y, s, size=38, col=INK, p=1.0, bg=WHITE, h=True, an="mm"):
    if p > 0: A.TXT.append((x, y, s, HEAD(size) if h else BODY(size, "SemiBold"), fade(col, bg, min(p, 1)), an))
def o1(L):
    ta = A.TA; bg = DG; tk = T(1, "keine")
    lab(540, 215, "2 Stunden", 124, WHITE, 1, bg); lab(540, 340, "Elternabend?", 116, WHITE, 1, bg); lab(540, 468, "Dieser Satz hilft.", 100, GOLD, 1, bg)
    cx, cy, r = 540, 840, 270; cv2.circle(L, (cx, cy), r, WHITE, -1, AA)
    cv2.ellipse(L, (cx, cy), (r - 8, r - 8), 0, -90, -30, (222, 110, 100), -1, AA)
    bigclock(L, cx, cy, r, -90 + (ta + 0.2) * 170, -90 + (ta + 0.2) * 170 / 12, DG)
    pc = (ta - tk + 0.1) / 0.4; cross(L, cx, cy, 185, pc, 50, WHITE); cross(L, cx, cy, 185, pc, 32, RED)
    return L
def o3(L): L = s3(L); lab(540, 215, "Alle sind müde", 100, DG); return L
def o6(L): L = s6(L); lab(540, 215, "Bei mir: + 30 bis 60 min", 76, DG); return L
def o4(L):
    ta = A.TA; lab(540, 215, "Für die ganze Klasse", 90, DG)
    lab(540, 300, "Baden-Württemberg", 46, MINT)
    rrect(L, 70, 350, 1010, 760, 40, fill=TINTM, line=MINT, th=8)
    rrect(L, 190, 530, 890, 600, 16, fill=(150, 110, 70), line=INK, th=5)
    for k in range(12):
        row, c = divmod(k, 6); p = pop(0.15 + 0.1 * k, 0.3)
        if p > 0: person(L, 230 + c * 124, (478 if row == 0 else 698) + int(4 * math.sin(ta * 3 + k)), 60, fade(MINT if k % 2 else DG, TINTM, p))
    pk = pop(T(4, "da,") - 0.1, 0.3)
    if pk > 0: cv2.circle(L, (950, 380), int(62 * pk), GOLD, -1, AA); cv2.circle(L, (950, 380), int(62 * pk), GOLDD, 7, AA); check(L, 947, 382, 66, DG, 16, pk)
    te = T(4, "Einzelfälle")
    if ta < te: person(L, 270, 985, 95, fade(PARENT, WHITE, 0.35))
    p = pop(te - 0.1, 0.35)
    if p > 0:
        person(L, 270, 985, int(95 * p), PARENT); lab(440, 925, "Einzelfälle", 72, DG, p, an="lm"); q = pop(T(4, "nicht") - 0.6, 0.3); lab(440, 1010, "grundsätzlich nicht hier", 50, RED, q, an="lm")
        pr = ease((ta - T(4, "gehören")) / 0.5); cv2.ellipse(L, (270, 950), (150, 150), 0, -90, -90 + 360 * pr, RED, 18, AA)
        if pr >= 0.99: cv2.line(L, (164, 844), (376, 1056), RED, 18, AA)
    return L
TINTM = (214, 240, 236)
def o8(L):
    ta = A.TA; lab(540, 205, "Sag einfach:", 100, DG)
    bubble(L, 60, 290, 1020, 740, 220, TINTM, DG)
    t1, t2 = T(8, "Abend"), T(8, "einen")
    if ta < t1 - 0.1:
        for k in range(3): cv2.circle(L, (470 + 70 * k, 515), 20, fade(DG, TINTM, 0.35 + 0.65 * (math.sin(ta * 7 - k) * 0.5 + 0.5)), -1, AA)
    p = pop(t1 - 0.1, 0.3); lab(540, 375, "„Der Abend ist nicht", 78, DG, p, TINTM); lab(540, 465, "für Einzelgespräche.", 78, DG, p, TINTM)
    q = pop(t2 - 0.1, 0.3); lab(540, 575, "Wir machen", 78, MINT, q, TINTM); lab(540, 662, "einen Termin.“", 78, MINT, q, TINTM)
    pface(L, 230, 985, 120, MINT, False); pface(L, 850, 985, 120, PARENT, False)
    rrect(L, 420, 850, 660, 1070, 18, fill=WHITE, line=INK, th=6); cv2.rectangle(L, (423, 853), (657, 905), DG, -1)
    for a in range(3):
        for b in range(4): cv2.circle(L, (463 + b * 51, 940 + a * 48), 10, GREYL, -1, AA)
    if q > 0: cv2.circle(L, (565, 988), int(34 * q), RED, 8, AA)
    pt = pop(T(8, "vereinbaren"), 0.3)
    if pt > 0: cv2.circle(L, (650, 855), int(52 * pt), GOLD, -1, AA); cv2.circle(L, (650, 855), int(52 * pt), GOLDD, 7, AA); check(L, 648, 857, 56, DG, 14, pt)
    return L
def o10(L): L = s10(L); kopf(A, "Und bei dir?", "Wie lange dauert deiner?", 76, 225, WHITE); return L
F = umbau.Film(A, [1, 3, 6, 4, 8, 10], ["ELTERNABEND", "DER ABEND", "UND DANACH?", "DIE REGEL", "DER SATZ", "UND BEI DIR?"], dark={1, 10},
    scenes={1: o1, 3: o3, 6: o6, 4: o4, 8: o8, 10: o10},
    path={3: [(1.0, 1.0, 540, 645), (1.9, 1.55, 770, 640), (3.5, 1.6, 770, 640)],
          6: [(4.2, 1.0, 540, 645), (5.1, 1.35, 540, 540), (6.5, 1.4, 540, 530), (7.2, 1.0, 540, 645)]}, zone={3: 285, 6: 280},
    sfx=[(1, T(1, "keine"), "whip", 0.45), (4, T(4, "gehören") + 0.4, "switch", 0.45), (8, T(8, "vereinbaren"), "mouse-click", 0.4)])
if __name__ == "__main__": umbau.main(F)
