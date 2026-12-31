# KI-Detektoren, Fassung 3: ein Heft unter Verdacht, vom Alarm bis zum Gespraech. Bauen: python3 film.py
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "reel_stimme"))
from basis import *
lade()
KIND = (230, 160, 70); ROT = (214, 72, 62); HR = (250, 214, 208)
def laptop(L, x0, y0, x1, y1, fill, rand=INK):
    rrect(L, x0, y0, x1, y1, 22, fill=INK); rrect(L, x0 + 16, y0 + 16, x1 - 16, y1 - 16, 12, fill=fill); cv2.fillPoly(L, [np.array([(x0 - 40, y1 + 34), (x1 + 40, y1 + 34), (x1, y1), (x0, y1)], np.int32)], GREY, AA); cv2.polylines(L, [np.array([(x0 - 40, y1 + 34), (x1 + 40, y1 + 34), (x1, y1), (x0, y1)], np.int32)], True, INK, 5, AA)
def f1(L):
    ta = zeit(); tu, tb, tn = T(1, "Und"), T(1, "Bewiesen"), T(1, "nichts"); titel("KI-Detektor schlägt an.", "Und was beweist das?", "Noch nichts." if ta > tn - 0.1 else "?" * (1 + int(max(ta, 0) * 2.5) % 3), (90, 92, 120), (205, 305, 425))
    al = 0.5 + 0.5 * math.sin(ta * 11) if ta < tu else 0.35; st = an(tn - 0.1, 0.22); bg = fade(ROT, (120, 30, 28), al)
    if ta < tu:
        for s in (-1, 1):
            for k in range(3): q = (ta * 1.6 + k / 3) % 1; cv2.ellipse(L, (540 + s * 262, 690), (int(30 + 110 * q), int(40 + 120 * q)), 0, -50 if s > 0 else 130, 50 if s > 0 else 230, fade(ROT, DG, 1 - q), 10, AA)
    gesicht(L, 118, 1035, 135, MINT, "oh" if ta < tu else "neutral", 1); gesicht(L, 962, 1035 + (5 * math.sin(ta * 28) if ta < tu else 0), 135, KIND, "sorge" if ta < tn else "froh", -1)
    tisch(L, 30, 1050, 1078); laptop(L, 270, 545, 810, 1040, bg)
    lab(540, 655, "KI-Verdacht!", 74, WHITE, 1 - an(tn - 0.2, 0.1), bg)
    w = 1.0; w2 = w + (0.03 * math.sin(ta * 9) - 0.03 if w >= 1 else 0); rrect(L, 330, 760, 750, 836, 24, fill=(90, 24, 22)); rrect(L, 338, 768, 338 + int(384 * w2) + 20, 828, 20, fill=GOLD)
    lab(540, 930, "Alarm!" if ta < tu else "Und jetzt?", 64, WHITE, 1, bg)
    for x, t0 in ((118, tu), (962, tu + 0.2)):
        p = an(t0, 0.25) * (1 - an(tn, 0.2))
        if p > 0.02: dreh(L, x, 780 - 10 * math.sin(ta * 4 + x), "?", int(110 * p) + 10, GOLD, 10 * math.sin(ta * 3 + x), p)
    if st > 0.02: s = 1.4 - 0.4 * st; rpoly(L, 540, 760, 640 * s, 180 * s, -6, WHITE, GOLD, 14); dreh(L, 540, 762, "Kein Beweis", int(102 * s), DG, -6, st)
    return L
def f2(L):
    ta = zeit(); tafel(L, "OpenAI schaltet ab", 96); tj, ta2, tz = T(2, "2023"), T(2, "abgeschaltet"), T(2, "zu")
    off = an(ta2 + 0.1, 0.2)
    laptop(L, 60, 360, 560, 730, fade((60, 66, 64), (200, 234, 222), off)); 
    if off < 0.5: lab(310, 470, "Detektor", 80, DG, 1, (200, 234, 222)); lab(310, 555, "von OpenAI", 56, DG, 1, (200, 234, 222)); x = 100 + 420 * (0.5 + 0.5 * math.sin(ta * 3)); cv2.line(L, (int(x), 385), (int(x), 705), MINT, 8, AA); lab(310, 645, "Prüfe Text" + "." * (1 + int(ta * 4) % 3), 48, MINT, 1, (200, 234, 222))
    else: lab(310, 545, "Aus.", 130, WHITE, off, (60, 66, 64))
    tisch(L, 20, 600, 764, 26)
    # Schalter
    rrect(L, 640, 430, 1000, 600, 85, fill=fade(ROT, MINT, off), line=INK, th=8); cv2.circle(L, (int(lerp(912, 728, off)), 515), 66, WHITE, -1, AA); cv2.circle(L, (int(lerp(912, 728, off)), 515), 66, INK, 7, AA); lab(int(lerp(750, 890, off)), 517, "AN" if off < 0.5 else "AUS", 60, WHITE, 1, fade(ROT, MINT, off))
    p = an(tj, 0.3)
    if p > 0.02: rrect(L, 690, 625, 950, 760, 16, fill=WHITE, line=INK, th=6); cv2.rectangle(L, (693, 628), (947, 660), RED, -1); lab(820, 712, "2023", 84, INK, p)
    # Zielscheibe: daneben
    for r, c in ((130, WHITE), (92, ROT), (52, WHITE), (20, ROT)): cv2.circle(L, (300, 965), r, c, -1, AA); cv2.circle(L, (300, 965), r, INK, 5, AA)
    for k, (dx, dy, t0) in enumerate(((-150, -60, 0.9), (118, 96, T(2, "Detektor")), (165, -80, tz), (-105, 118, T(2, "ungenau")))):
        q = min(max((ta - t0) / 0.22, 0), 1)
        if q > 0: x, y = lerp(1000, 300 + dx, q), lerp(840, 965 + dy, q); cv2.line(L, (int(x), int(y)), (int(x + 90), int(y - 34)), INK, 9, AA); cv2.circle(L, (int(x), int(y)), 11, GOLD, -1, AA); cv2.line(L, (int(x + 90), int(y - 34)), (int(x + 112), int(y - 60)), ROT, 9, AA); cv2.line(L, (int(x + 90), int(y - 34)), (int(x + 120), int(y - 34)), ROT, 9, AA)
    pille(L, 560, 880, 1000, 985, "Zu ungenau", 66, an(tz + 0.55, 0.2), ROT)
    return L
def f3(L):
    ta = zeit(); tafel(L, "Und in Baden-Württemberg?", 84); ts, tn = T(3, "Solche"), T(3, "nicht")
    u = ease((ta + 0.5) / 0.8); o = int((1 - u) * 500)
    rrect(L, 172, 362 + o, 932, 1062 + o, 16, fill=(190, 215, 207)); rrect(L, 160, 350 + o, 920, 1050 + o, 16, fill=PAPER, line=INK, th=7)
    lab(540, 420 + o, "Zentrum für Schulqualität", 52, DG, 1, PAPER); lab(540, 482 + o, "und Lehrerbildung (ZSL), BW", 46, MINT, 1, PAPER); cv2.line(L, (210, 528 + o), (870, 528 + o), GREYL, 6, AA)
    for k in range(3):
        q = ease((ta - T(3, "Zentrum") - 0.35 * k) / 0.35)
        if q > 0: cv2.line(L, (220, 590 + 46 * k + o), (int(lerp(220, 860 - (k == 2) * 220, q)), 590 + 46 * k + o), GREY, 13, AA)
    a = an(ts - 0.1, 0.25); b = an(tn - 0.1, 0.25)
    if a > 0.02: rrect(L, 205, 735, 205 + int(670 * a), 1005, 14, fill=HR if b > 0.5 else HELLGOLD); c = HR if b > 0.5 else HELLGOLD; lab(540, 795, "„... die Nutzung solcher Tools", 45, INK, a, c); lab(540, 868, "nicht", 86, RED, b, c); lab(540, 948, "zu empfehlen.“", 56, INK, b, c)
    lx, ly = (int(380 + 230 * math.sin(ta * 1.9)), int(640 + 30 * math.cos(ta * 3))) if ta < ts else (int(lerp(610, 1300, ease((ta - ts) / 0.4))), int(lerp(640, 560, ease((ta - ts) / 0.4))))
    if ta < ts + 0.4: lens(L, lx, ly, 84)
    if b > 0.02: plakette(L, 925, 690, 76, b, False)
    gesicht(L, 100, 1045, 120, MINT, "neutral" if ta < ts else "froh", 1); gesicht(L, 978, 1045, 120, KIND, "neutral" if ta < tn else "froh", -1)
    return L
def f4(L):
    ta = zeit(); tafel(L, "Besser: kurz nachfragen", 88); tl, tf, tw, tg = T(4, "Lösungsweg"), T(4, "frag"), T(4, "Wie"), T(4, "gekommen")
    b = an(tw - 0.25, 0.25)
    rrect(L, 100, 350, 980, 610, 20, fill=PAPER, line=INK, th=7); lab(150, 402, "Dein Lösungsweg", 54, DG, 1, PAPER, an="lm")
    ZE = ("1. Idee", "2. Entwurf", "3. Antwort"); st = (-1, tl, tl + 0.55)
    for k, s in enumerate(ZE):
        x = 245 + k * 295; p = an(st[k], 0.3); w = 238
        rrect(L, x - w // 2, 455, x + w // 2, 570, 16, fill=HELLGOLD if p > 0.5 else (238, 243, 241), line=INK if p > 0.5 else GREYL, th=5); lab(x, 514, s, 42, INK, p, HELLGOLD)
        if k and p > 0.02: arrow(L, (x - w // 2 - 52, 512), (x - w // 2 - 6, 512), MINT, 10, 26)
    if b > 0.02: sprech(L, 60, 635, 735, 822, 250, ["„Wie bist du darauf", "gekommen?“"], 62, b)
    q = an(tg + 0.1, 0.25)
    if q > 0.02: sprech(L, 770, 680, 1030, 822, 850, ["„Also ...“"], 52, q, WHITE, KIND)
    gesicht(L, 250, 1030 - int(6 * abs(math.sin(ta * 4))), 150, MINT, "froh"); gesicht(L, 850, 1030, 150, KIND, "neutral" if ta < tg else "froh", -1)
    tisch(L, 400, 700, 1078); blatt(L, 550, 1052, 150, 56, -3, 2, WHITE)
    p = an(tf, 0.25) * (1 - an(tw - 0.5, 0.2))
    if p > 0.02: pille(L, 330, 700, 750, 800, "Kurz reden", 62, p, MINT)
    return L
def f5(L):
    ta = zeit(); lab(540, 215, "KI bei Hausaufgaben:", 92, WHITE, 1, DG); lab(540, 325, "Was machst du?", 112, GOLD, 1, DG)
    for k, s in enumerate(("Verbieten", "Erlauben", "Darüber reden")):
        on = int(max(ta, 0) / 0.5) % 3 == k; c = GOLD if on else BODEND; y = 460 + k * 135; rrect(L, 190, y - 54, 890, y + 54, 34, fill=c, line=GOLD, th=7); lab(540, y + 2, s, 70, DG if on else WHITE, 1, c)
    gesicht(L, 400, 1030 - int(12 * abs(math.sin(ta * 5))), 150, MINT, "froh"); gesicht(L, 680, 1030 - int(12 * abs(math.sin(ta * 5 + 1))), 150, KIND, "froh")
    return L
F = film({1: f1, 2: f2, 3: f3, 4: f4, 5: f5}, ["KI-DETEKTOR", "ZU UNGENAU", "OFFIZIELL", "STATTDESSEN", "UND DU?"],
    {1: [2, 2, 2, 2, 3], 2: [3, 2, 1, 2, 2, 3], 3: [3, 2, 3, 3, 3], 4: [1, 4, 5, 3, 2], 5: [3, 2, 3]}, cover=4.75,
    sfx=[(1, T(1, "nichts") - 0.05, "shutter-modern", 0.2), (2, T(2, "abgeschaltet"), "switch", 0.3), (3, 0.0, "page-turn", 0.25)])
if __name__ == "__main__": los(F)
