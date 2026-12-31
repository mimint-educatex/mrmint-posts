import sys, os
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H_, os.path.join(H_, "..", "tools", "reel_stimme")]
import anim as A
from anim import *
import umbau
from umbau import kopf
def o1(L):
    ta = A.TA; bg = DG; tn = T(1, "nicht")
    lab(540, 215, "KI-Detektor", 116, WHITE, 1, bg=bg, h=True); lab(540, 335, "schlägt an?", 116, WHITE, 1, bg=bg, h=True)
    lab(540, 465, "Kein Beweis.", 124, GOLD, 1, bg=bg, h=True)
    SC = (236, 246, 243)
    rrect(L, 130, 560, 950, 1050, 40, fill=(6, 36, 29), line=WHITE, th=9); rrect(L, 165, 595, 915, 1015, 20, fill=SC)
    cv2.rectangle(L, (490, 1050), (590, 1100), WHITE, -1); rrect(L, 370, 1096, 710, 1124, 12, fill=WHITE)
    for k, y in enumerate((660, 730, 800, 870, 940)):
        x1 = 560 - (k % 2) * 90; cv2.line(L, (215, y), (x1, y), (190, 205, 200), 16, AA)
        sw = (ta * 1.1 + 0.4) % 1.6 / 1.2 * 380 + 640
        if sw > y: cv2.line(L, (215, y), (x1, y), GOLD, 16, AA)
    lens2(L, 390 + int(110 * math.sin(ta * 2.4)), int(min((ta * 1.1 + 0.4) % 1.6 / 1.2 * 380 + 600, 930)), 66, GOLDD, 13, alpha=0.3)
    # Alarm
    cx, cy = 755, 800; q = ease((ta - tn) / 0.3); col = fade(GREY, RED, q); w = 0 if q > 0.5 else math.sin(ta * 24) * 8
    for r in (0, 1):
        if q < 0.5 and math.sin(ta * 9 - r) > -0.2:
            for a0 in (-35, 145): cv2.ellipse(L, (cx, cy), (118 + r * 26, 118 + r * 26), 0, a0, a0 + 70, col, 9, AA)
    bell(L, int(cx + w), cy - 10, 62, col)
    cross(L, cx, cy, 105, (ta - tn) / 0.35, 26, RED)
    return L
def o3(L):
    s3(L); kopf(A, "", "OpenAI: Detektor aus", 88, 230, DG)
    L[960:1130] = 255
    p = pop(T(3, "niedriger"), 0.3)
    if p > 0: lab(540, 1010 + int((1 - p) * 20), "Grund: zu ungenau", 78, RED, p, h=True)
    return L
def o7(L):
    s7(L); kopf(A, "Landeszentrum", "", 10, 0, DG); kopf(A, "BW", "", 10, 0, DG)
    lab(540, 330, "ZSL", 120, DG, 1, h=True); lab(540, 440, "Baden-Württemberg", 58, MINT, 1, h=True)
    p = pop(T(7, "empfehlen.") - 0.75, 0.3); L[870:1130, 470:1040] = 255
    if p > 0: lab(700, 985, "nicht empfohlen", 70, RED, p, h=True)
    return L
def o8(L):
    ta = A.TA; lab(540, 225, "Lösungsweg zeigen lassen", 72, DG, 1, h=True)
    heft(L, 540, 720, 860, 800, 0, PAPER, nl=0)
    for k in range(1, 9): cv2.line(L, (160, 320 + k * 88), (966, 320 + k * 88), GREYL, 3, AA)
    f = HEAD(84)
    def z(y, l, r, p, hl=0):
        if p <= 0: return
        if hl > 0: rrect(L, 190, y - 60, int(190 + 610 * hl), y + 60, 18, fill=(255, 238, 180), line=GOLDD, th=5)
        A.TXT.append((530, y, l, f, fade(DG, PAPER, p), "rm")); A.TXT.append((560, y, r, f, fade(DG, PAPER, p), "lm"))
    zw = pop(T(8, "Zwischenständen."), 0.4)
    z(420, "3x + 5", "= 20", 1); z(620, "3x", "= 15", pop(T(8, "Lösungsweg"), 0.3), zw); z(820, "x", "= 5", pop(T(8, "sichtbar"), 0.3))
    for y, n, t0 in ((520, "erst 5 abziehen", T(8, "Notizen")), (720, "dann durch 3", T(8, "Notizen") + 0.35)):
        p = pop(t0, 0.3)
        if p > 0: lab(740, y, n, 46, GOLDD, p, bg=PAPER); arrow(L, (545, y - 34), (545, y + 34), fade(GOLDD, PAPER, p), 8, 24)
    return L
def o9(L):
    ta = A.TA; lab(540, 195, "Kurz mündlich nachfragen", 72, DG, 1, h=True)
    person(L, 300, 870, 110, DG); person(L, 780, 870, 110, MINT)
    tq = T(9, "Erklär"); tm = T(9, "mündliche"); ta_ = T(9, "bist.") - 0.45
    if ta > tm:
        bubble(L, 170, 310, 640, 500, 280, (255, 243, 205), DG)
        if ta < tq:
            for k in range(3): cv2.circle(L, (335 + k * 70, 405), 16, fade(DG, (255, 243, 205), 0.4 + 0.6 * (math.sin(ta * 7 - k) * 0.5 + 0.5)), -1, AA)
        else: A.TXT.append((405, 372, "Wie kamst", HEAD(66), DG, "mm")); A.TXT.append((405, 446, "du darauf?", HEAD(66), DG, "mm"))
    p = pop(ta_, 0.35)
    if p > 0:
        w, h = int(180 * (0.75 + 0.25 * p)), int(75 * (0.75 + 0.25 * p)); bubble(L, 760 - w, 620 - h, 760 + w, 620 + h, 780, TINT, DG)
        check(L, 760, 620, 80, MINT, 18, min(max((ta - ta_ - 0.15) / 0.35, 0), 1))
    return L
def o10(L): s10(L); kopf(A, "Und bei dir?", "Wie löst du das?", 104, 255, WHITE); return L
F = umbau.Film(A, [1, 3, 7, 8, 9, 10], ["KI IN DER SCHULE", "OPENAI", "OFFIZIELL AUS BW", "BESSER 1", "BESSER 2", "UND BEI DIR?"], dark={1, 10},
    scenes={1: o1, 3: o3, 7: o7, 8: o8, 9: o9, 10: o10}, cuts={1: (1.16, 5.28)},
    path={7: [(0.4, 1.0, 540, 645), (1.6, 1.4, 540, 440), (3.6, 1.45, 540, 440), (4.6, 1.0, 540, 645)],
          9: [(2.6, 1.0, 540, 645), (3.7, 1.16, 500, 600), (5.0, 1.18, 540, 640), (5.7, 1.18, 540, 640)]}, zone={9: 245},
    sfx=[(1, T(1, "nicht"), "whip", 0.45), (3, T(3, "abgeschaltet,"), "switch", 0.6), (7, T(7, "Erkennung") + 0.1, "whip", 0.4), (9, T(9, "Erklär"), "mouse-click", 0.35)])
if __name__ == "__main__": umbau.main(F)
