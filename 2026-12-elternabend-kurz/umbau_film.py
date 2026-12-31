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
    lab(540, 215, "2 Stunden", 124, WHITE, 1, bg); lab(540, 340, "Elternabend?", 116, WHITE, 1, bg); lab(540, 468, "So geht's kürzer.", 104, GOLD, 1, bg)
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
    t1, t2 = T(8, "sagen,"), T(8, "einen")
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
def karte(L, x, y, w, h, col, line, nl=2, th=6):
    rrect(L, int(x - w / 2), int(y - h / 2), int(x + w / 2), int(y + h / 2), 16, fill=col, line=line, th=th)
    for k in range(nl): cv2.line(L, (int(x - w / 2 + 26), int(y - 16 + k * 34)), (int(x + w / 2 - 30 - (k % 2) * 60), int(y - 16 + k * 34)), line, 9, AA)
def o11(L):  # Punkte sortieren: relevant oder nur Info
    ta = A.TA; lab(540, 215, "1. Vorher aussortieren", 86, DG)
    tr1, ti = T(11, "relevant,"), T(11, "Info?")
    p1, p2 = pop(tr1 - 0.1, 0.3), pop(ti - 0.1, 0.3)
    rrect(L, 60, 640, 520, 1140, 28, fill=TINTM, line=MINT, th=8); rrect(L, 560, 640, 1020, 1140, 28, fill=(238, 241, 240), line=GREY, th=6)
    lab(290, 705, "Relevant", 72, DG, 0.35 + 0.65 * p1, TINTM); lab(790, 705, "Nur Info", 72, (90, 105, 100), 0.35 + 0.65 * p2, (238, 241, 240))
    start = [(210, 370), (540, 350), (870, 375), (330, 520), (750, 525)]; ziel = [(290, 830), (790, 830), (790, 935), (290, 935), (790, 1040)]
    t0 = [tr1 - 0.35, ti - 0.5, ti - 0.35, tr1 - 0.15, ti - 0.2]; gut = [1, 0, 0, 1, 0]
    for k in range(5):
        q = ease((ta - t0[k]) / 0.5); wob = 7 * math.sin(ta * 3 + k * 1.4) * (1 - q)
        x, y = lerp(start[k][0], ziel[k][0], q), lerp(start[k][1], ziel[k][1], q) + wob - 60 * math.sin(math.pi * q)
        c = fade(TINTG if gut[k] else GREYL, WHITE, q); ln = fade(GOLDD if gut[k] else GREY, INK, q)
        karte(L, x, y, lerp(270, 380, q), lerp(120, 88, q), c, ln)
    if p1 > 0: cv2.circle(L, (505, 655), int(56 * p1), GOLD, -1, AA); cv2.circle(L, (505, 655), int(56 * p1), GOLDD, 7, AA); check(L, 502, 657, 60, DG, 15, p1)
    return L
TINTG = (255, 240, 190)
def o12(L):  # viel Text wird zu drei Punkten
    ta = A.TA; lab(540, 215, "2. Kurz und knapp", 96, DG); q = ease((ta - 0.5) / 1.6)
    rrect(L, 130, 310, 950, 1135, 26, fill=PAPER, line=INK, th=7)
    for k in range(13):
        y = 380 + k * 56; x1 = 880 - (k * 97 % 150)
        cv2.line(L, (200, y), (int(lerp(x1, 200, q)), y), fade(GREY, PAPER, 1 - q), 13, AA) if q < 0.98 else None
    for k in range(3):
        p = pop(T(12, "formuliere") + 0.15 + 0.45 * k, 0.3); y = 480 + k * 235
        if p > 0:
            cv2.circle(L, (270, y), int(62 * p), MINT, -1, AA); lab(270, y + 3, str(k + 1), 76, WHITE, p, MINT)
            cv2.line(L, (380, y), (int(380 + (430 - k * 60) * p), y), DG, 34, AA)
    return L
def o13(L):  # Brief und Folien, niemand schreibt mit
    ta = A.TA; lab(540, 215, "3. Der Rest kommt danach", 76, DG); b = int(7 * math.sin(ta * 2.6))
    pb, pf = pop(T(13, "Elternbrief") - 0.1, 0.3), pop(T(13, "Folien,") - 0.1, 0.3)
    c = fade((255, 240, 190), WHITE, pb); mail(L, 285, 480 + b, 380, c, DG, 9); lab(285, 675, "Elternbrief", 58, DG, 0.4 + 0.6 * pb)
    rrect(L, 600, 345 - b, 990, 590 - b, 18, fill=fade(TINTM, WHITE, pf), line=DG, th=9); cv2.line(L, (795, 590 - b), (795, 625 - b), DG, 12, AA); cv2.line(L, (715, 625 - b), (875, 625 - b), DG, 12, AA)
    cv2.line(L, (645, 405 - b), (840, 405 - b), MINT, 20, AA)
    for k in range(3): cv2.line(L, (645, 460 + k * 42 - b), (930 - (k % 2) * 90, 460 + k * 42 - b), GREY, 10, AA)
    lab(795, 675, "Folien", 58, DG, 0.4 + 0.6 * pf)
    pm = pop(T(13, "mitschreiben") - 0.1, 0.3)
    for k, x in enumerate((230, 540, 850)): pface(L, x, 1075, 92, (MINT, PARENT, DG)[k], False)
    if pm > 0:
        rrect(L, 190, 765, 890, 905, 36, fill=fade(DG, WHITE, pm)); lab(540, 837, "Mitschreiben? Nein.", 68, WHITE, pm, DG)
    return L
def o8b(L):
    L = o8(L); A.TXT[:] = [x for x in A.TXT if x[2] != "Sag einfach:"]; lab(540, 205, "4. Extra-Termin geben", 84, DG); return L
# Stimmfassung: STIMME=lebendig nimmt audio_lebendig/ (eigene Wortzeiten und eigenes Tempo), STIMME=schnell die alte Aufnahme mit mehr Tempo
import json
ST = os.environ.get("STIMME", "natur"); AUDIO = "audio_" + ST if ST else "audio_f"
if ST:
    _d = json.load(open(AUDIO + "/worte.json")); umbau.K = _d["tempo"]
    for k_, v_ in _d["worte"].items(): A.WORDS[int(k_)] = [tuple(x) for x in v_]
def gruppen(i, ns):  # Untertitel aus Wortzahlen je Zeile
    assert sum(ns) == len(A.WORDS[i]), i
    w = A.WORDS[i]; out = []; a = 0
    for n in ns:
        b = a + n; ende = w[b][1] - 0.02 if b < len(w) else w[-1][2] + 0.5
        out.append((w[a][1] - 0.05 if a == 0 else w[a][1] - 0.02, ende, [x[0] for x in w[a:b]])); a = b
    return out
# ===== Fassung 4 (STIMME=natur ist jetzt Standard, STIMME=schnell und lebendig waren Vergleichsproben) =====
from umbau import blase
def e1(L):
    ta = A.TA; bg = DG
    lab(540, 205, "Elternabend vorbei.", 100, WHITE, 1, bg); lab(540, 310, "Und dann noch bis zu", 88, WHITE, 1, bg); lab(540, 430, "1 Stunde Gespräche.", 94, GOLD, 1, bg)
    rrect(L, 0, 1112, 1080, 1165, 0, fill=(30, 94, 77))
    clock(L, 905, 640, 105, -90 + (ta + 0.3) * 76, 180 + (ta + 0.3) * 6.3, GOLD, 11)
    pface(L, 890, 1050, 120, MINT, True)
    n = 2 + (ta > 0.55) + (ta > T(21, "noch")) + (ta > T(21, "eine"))
    for k in range(n):
        x = 645 - k * 136; e = 1.0 if k < 2 else ease((ta - (0.55, T(21, "noch"), T(21, "eine"))[k - 2]) / 0.35)
        pface(L, int(x - (1 - e) * 260), 1050 - int(5 * abs(math.sin(ta * 3 + k))), 100, (PARENT, (230, 190, 90), (150, 200, 190), PARENT, (230, 190, 90))[k], False)
    b = int(5 * math.sin(ta * 3)); blase(L, 215, 590 + b, 755, 760 + b, 610, (255, 255, 255), MINT, 7); lab(485, 677 + b, "Haben Sie kurz?", 62, DG, 1, WHITE)
    return L
def e8(L):
    ta = A.TA; lab(540, 205, "1. Extra-Termin geben", 86, DG); t2 = T(8, "einen")
    blase(L, 64, 294, 1016, 740, 200, TINTM, DG)
    lab(540, 375, "„Der Abend ist nicht", 78, DG, 1, TINTM); lab(540, 465, "für Einzelgespräche.", 78, DG, 1, TINTM)
    q = pop(t2 - 0.1, 0.3); lab(540, 575, "Wir machen", 78, MINT, q, TINTM); lab(540, 662, "einen Termin.“", 78, MINT, q, TINTM)
    pface(L, 230, 985 - int(5 * abs(math.sin(ta * 4))), 120, MINT, False); pface(L, 850, 985, 120, PARENT, False)
    rrect(L, 420, 850, 660, 1070, 18, fill=WHITE, line=INK, th=6); cv2.rectangle(L, (423, 853), (657, 905), DG, -1)
    for a in range(3):
        for b in range(4): cv2.circle(L, (463 + b * 51, 940 + a * 48), 10, GREYL, -1, AA)
    if q > 0: cv2.circle(L, (565, 988), int(34 * q), RED, 8, AA)
    pt = pop(T(8, "vereinbaren"), 0.3)
    if pt > 0: cv2.circle(L, (650, 855), int(52 * pt), GOLD, -1, AA); cv2.circle(L, (650, 855), int(52 * pt), GOLDD, 7, AA); check(L, 648, 857, 56, DG, 14, pt)
    return L
THEMEN = ["Hausaufgaben", "Material", "Ferienplan", "Regeln", "Kontakte"]  # Beispiele auf den Karten, 1 und 4 relevant
def e11(L):
    ta = A.TA; lab(540, 215, "2. Abend kurz planen", 90, DG); tr1, ti = T(11, "relevant,"), T(11, "Info?"); GR = (238, 241, 240)
    p1, p2 = pop(tr1 - 0.1, 0.3), pop(ti - 0.1, 0.3)
    rrect(L, 60, 640, 520, 1140, 28, fill=TINTM, line=MINT, th=8); rrect(L, 560, 640, 1020, 1140, 28, fill=GR, line=GREY, th=6)
    lab(290, 705, "Relevant", 72, DG, 0.35 + 0.65 * p1, TINTM); lab(790, 705, "Nur Info", 72, (90, 105, 100), 0.35 + 0.65 * p2, GR)
    start = [(225, 370), (560, 350), (870, 375), (330, 520), (750, 525)]; ziel = [(290, 835), (790, 835), (790, 945), (290, 945), (790, 1055)]
    t0 = [tr1 - 0.45, ti - 0.6, ti - 0.42, tr1 - 0.2, ti - 0.24]; gut = [1, 0, 0, 1, 0]
    for k in range(5):
        da = 1.0 if k == 0 else ease((ta - (0, 0.45, 0.95, 1.45, 1.95)[k]) / 0.3)
        if da <= 0: continue
        q = ease((ta - t0[k]) / 0.45); wob = 7 * math.sin(ta * 3 + k * 1.4) * (1 - q)
        x, y = lerp(start[k][0], ziel[k][0], q), lerp(start[k][1], ziel[k][1], q) + wob - (1 - da) * 160; w = lerp(360 if k == 0 else 280, 390, q)
        c = fade(TINTG if gut[k] else GREYL, WHITE, q); ln = fade(GOLDD if gut[k] else GREY, INK, q)
        rrect(L, int(x - w / 2), int(y - 46), int(x + w / 2), int(y + 46), 16, fill=c, line=ln, th=6); lab(int(x), int(y) + 2, THEMEN[k], 48, INK, 1, c)
    if p1 > 0: cv2.circle(L, (505, 655), int(56 * p1), GOLD, -1, AA); cv2.circle(L, (505, 655), int(56 * p1), GOLDD, 7, AA); check(L, 502, 657, 60, DG, 15, p1)
    return L
def e13(L): return o13(L)
MUSIK = os.environ.get("MUSIK", "beat")
# ===== Fassung 5: eine durchgehende Geschichte mit denselben Figuren =====
WAND = (222, 240, 235); BODENH = (193, 224, 215); BODEND = (30, 94, 77); ELT = (PARENT, (230, 190, 90), (120, 175, 165), (205, 130, 95), (150, 140, 190))
def tafel(L, s, size):
    rrect(L, 50, 160, 1030, 312, 18, fill=(150, 110, 70), line=INK, th=5); rrect(L, 68, 178, 1012, 294, 8, fill=DG); lab(540, 238, s, size, WHITE, 1, DG)
def gesicht(L, cx, cy, s, col, art, blick=0):  # froh, neutral, muede
    person(L, cx, cy, s, col); r = int(s * 0.45); hy = cy - int(s * 0.9)
    if art != "neutral": face(L, cx, hy, r, art == "muede"); return
    for sg in (-1, 1): cv2.circle(L, (cx + sg * int(r * 0.38) + int(blick * r * 0.2), hy - int(r * 0.08)), max(int(r * 0.11), 2), INK, -1, AA)
    cv2.line(L, (cx - int(r * 0.3), hy + int(r * 0.42)), (cx + int(r * 0.3), hy + int(r * 0.42)), INK, max(int(r * 0.08), 3), AA)
def f1(L):
    ta = A.TA; bg = DG; t3, t4 = T(21, "noch"), T(21, "eine")
    lab(540, 215, "Der Elternabend ist", 100, WHITE, 1, bg); lab(540, 335, "keine Sprechstunde.", 102, GOLD, 1, bg)
    pz = ease((ta - t3 + 0.6) / 0.3); rrect(L, 640, 425, 1030, 500, 34, fill=fade((190, 62, 50), bg, max(pz, 0.0))) if pz > 0.02 else None; lab(835, 464, "+ bis zu 60 Min", 48, WHITE, pz, (190, 62, 50))
    clock(L, 935, 622, 95, -90 + (ta + 0.3) * 76, 180 + (ta + 0.3) * 6.3, GOLD, 11)
    gesicht(L, 905, 1050 + int(16 * min(max(ta, 0) / 4.5, 1)), 135, MINT, "neutral" if ta < 0.55 else "muede")
    zeit = [-1, -1, 0.55, t3, t4]
    for k in range(5):
        if ta < zeit[k]: continue
        e = 1.0 if k < 2 else ease((ta - zeit[k]) / 0.35); gesicht(L, int(660 - k * 142 - (1 - e) * 280), 1052 - int(6 * abs(math.sin(ta * 3.2 + k))), 112, ELT[k], "froh")
    for (x0, y0, x1, y1, tx, s, t0) in ((24, 590, 504, 700, 60, "Geht ganz schnell!", t4 + 0.1), (122, 745, 484, 853, 370, "Nur eine Frage!", 0.7), (500, 745, 864, 853, 650, "Haben Sie kurz?", -1)):
        p = 1.0 if t0 < 0 else ease((ta - t0) / 0.25)
        if p > 0.02:
            oy = int((1 - p) * 30); blase(L, x0, y0 + oy, x1, y1 + oy, tx, WHITE, MINT, 6, 30); lab((x0 + x1) // 2, (y0 + y1) // 2 + oy + 2, s, 42, DG, p, WHITE)
    return L
def zettel(L, x, y, p):
    if p <= 0: return
    w, h = int(52 * p), int(62 * p); rrect(L, x - w, y - h, x + w, y + h, 8, fill=WHITE, line=INK, th=5); cv2.rectangle(L, (x - w + 3, y - h + 3), (x + w - 3, y - h + int(30 * p)), GOLD, -1)
    if p > 0.9: check(L, x - 2, y + 16, 46, MINT, 11, 1.0)
def f2(L):
    ta = A.TA; tafel(L, "1. Extra-Termin geben", 82); te, tv = T(8, "einen"), T(8, "vereinbaren")
    ts = T(8, "sagen,"); q = ease((ta - te + 0.15) / 0.3); y1 = int(lerp(570, 740, q))
    blase(L, 70, 350, 1010, y1, 860, WHITE, DG)
    s1, s2 = ease((ta - ts) / 0.25), ease((ta - T(8, "nicht") + 0.1) / 0.25)
    if ta < ts:
        for k in range(3): cv2.circle(L, (460 + 80 * k, 460 - int(16 * max(math.sin(ta * 9 - k * 0.9), 0))), 19, DG, -1, AA)
    lab(540, 420, "„Der Abend ist nicht", 78, DG, s1); lab(540, 508, "für Einzelgespräche.", 78, DG, s2); q2 = ease((ta - te - 0.06) / 0.25); lab(540, 600, "Wir machen", 76, MINT, q2); lab(540, 682, "einen Termin.“", 76, MINT, q2)
    gesicht(L, 905, 1050 - int(7 * abs(math.sin(ta * 4))), 135, MINT, "froh")
    for k in (4, 3, 2, 1, 0):
        z = ease((ta - T(8, "einen") - 0.07 * k) / 0.22); g = min(max((ta - tv + 0.2 - 0.11 * (4 - k)) / 0.8, 0), 1); g = g * g
        x = int(660 - k * 142 - g * 1000); y = 1052 - int((10 if g > 0 else 5) * abs(math.sin(ta * (9 if g > 0 else 3) + k)))
        if x > -140:
            fr = ease((ta - T(8, "nicht") - 0.22 * k) / 0.25) * (1 - ease((ta - te + 0.1) / 0.2)); bl = (1 if k % 2 else -1) * math.sin(max(ta - T(8, "nicht"), 0) * 3) if z <= 0.5 else 0
            gesicht(L, x, y - int(14 * math.sin(math.pi * min(fr, 1)) if fr < 1 else 0), 112, ELT[k], "froh" if z > 0.5 or ta < 0.3 + 0.24 * k else "neutral", bl)
            if fr > 0.02: lab(x, y - 205, "?", int(40 + 44 * fr), GOLDD, fr, WAND)
            zettel(L, x + 34, y + 25, z)
    return L
PUNKTE = [("Hausaufgaben", 1), ("Material", 0), ("Ferienplan", 0), ("Regeln", 1), ("Kontakte", 0)]  # Beispiele, 1 = relevant
def f3(L):
    ta = A.TA; tafel(L, "2. Abend kurz planen", 88); tr1, tn = T(11, "relevant,"), T(11, "nur")
    rrect(L, 122, 352, 978, 1150, 20, fill=(190, 215, 207)); rrect(L, 110, 340, 966, 1138, 20, fill=PAPER, line=INK, th=7)
    lab(538, 410, "Tagesordnung", 68, DG, 1, PAPER); cv2.line(L, (170, 462), (906, 462), GREYL, 5, AA)
    f = HEAD(66); n0 = 0
    for k, (s, gut) in enumerate(PUNKTE):
        y = 535 + k * 126; da = ease((ta - 0.15 - 0.5 * k) / 0.25); m = ease((ta - tr1 + 0.25 - 0.2 * n0) / 0.3) if gut else 0
        st = ease((ta - tn - 0.13 * (k - n0)) / 0.2) if not gut else 0; w = ease((ta - T(11, "Info?") - 0.05 * k) / 0.45) if not gut else 0
        if gut: n0 += 1
        dx = int(90 * w * w); tw = int(f.getlength(s))
        if gut and m > 0: rrect(L, 236, y - 54, 236 + int((tw + 60) * m), y + 54, 18, fill=(255, 232, 160))
        if w < 1:
            A.TXT.append((265 + dx, y, s, f, fade(INK, PAPER, (1 - w) * da), "lm"))
            if st > 0: cv2.line(L, (250 + dx, y + 8), (250 + dx + int((tw + 30) * st), y - 6), fade(RED, PAPER, 1 - w), 14, AA)
        if da < 0.05: continue
        cv2.circle(L, (190, y), 34, fade(MINT, PAPER, 1) if gut and m > 0.5 else WHITE, -1, AA); cv2.circle(L, (190, y), 34, MINT if gut and m > 0.5 else GREY, 6, AA)
        if gut and m > 0.5: check(L, 188, y + 1, 40, WHITE, 10, ease((m - 0.5) * 2))
        if not gut and st > 0.5: cross(L, 190, y, 15, 1.0, 8, RED)
    # Stift liest mit und wandert zu dem, was gerade passiert
    if ta < tr1 - 0.3: kk = min(max((ta - 0.1) / 0.5, 0), 4.99); yy = 565 + 126 * int(kk); xx = 265 + min((kk % 1) * 1.15, 1) * HEAD(66).getlength(PUNKTE[int(kk)][0]) + 6 * math.sin(ta * 30)
    elif ta < tn - 0.1: yy = lerp(535, 913, ease((ta - tr1 + 0.05) / 0.35)); xx = 790
    else: yy = lerp(661, 1039, min((ta - tn) / 0.36, 1)); xx = 740 + 40 * math.sin(ta * 20)
    L[:] = A.text(L, A.TXT); A.TXT.clear()
    a = (14 if ta > 2.05 else 48) if ta < tr1 - 0.3 else -40; rpoly(L, *tr(xx, yy, a, 110, 0), 190, 40, a, GOLD, INK, 5); rpoly(L, *tr(xx, yy, a, 190, 0), 34, 40, a, RED, INK, 5); cv2.fillPoly(L, [np.array([tr(xx, yy, a, 16, -20), tr(xx, yy, a, 16, 20), tr(xx, yy, a, -20, 0)], np.int32)], INK, AA)
    return L
def f4(L):
    ta = A.TA; tafel(L, "3. Der Rest kommt danach", 74); tb, tf, tm = T(13, "Elternbrief"), T(13, "Folien,"), T(13, "mitschreiben")
    pf = ease((ta - tf + 0.1) / 0.3); rrect(L, 330, 345, 750, 600, 18, fill=fade((255, 240, 190), WHITE, pf), line=DG, th=9); lab(540, 402, "Folien", 60, DG, 0.45 + 0.55 * pf, fade((255, 240, 190), WHITE, pf))
    for k in range(3): cv2.line(L, (380, 465 + k * 42), (700 - (k % 2) * 110, 465 + k * 42), MINT if k == 0 else GREY, 12, AA)
    pm = ease((ta - tm + 0.1) / 0.25)
    for k, x in enumerate((200, 540, 880)):
        y = 1040 - int(5 * abs(math.sin(ta * 3 + k))); gesicht(L, x, y, 140, ELT[k], "neutral" if ta < tb else "froh")
        rrect(L, x - 145, 1090, x + 145, 1122, 8, fill=(150, 110, 70), line=INK, th=4)
        # Schreibblock und Stift, der Stift faellt weg
        rrect(L, x - 20, 1052, x + 88, 1094, 5, fill=WHITE, line=INK, th=4); [cv2.line(L, (x - 8, 1062 + 11 * z), (int(x - 8 + 80 * min(max((ta - 0.1 - 0.6 * z) / 0.6, 0), 1)), 1062 + 11 * z), GREY, 4, AA) for z in range(3) if ta > 0.15 + 0.6 * z]; fall = max(ta - tm - 0.12 * k, 0); sx = x + 40 + (6 * math.sin(ta * 13 + k) if fall == 0 else 220 * fall); sy = 1050 - 260 * fall + 1500 * fall * fall; an = -55 + 420 * fall
        if sy < 1230: rpoly(L, *tr(sx, sy, an, 48, 0), 96, 20, an, GOLD, INK, 4)
        q = min(max((ta - tb + 0.35 - 0.1 * k) / 0.55, 0), 1); e = q * q * (3 - 2 * q)
        if q > 0: ex, ey = lerp(540, x - 62, e), lerp(640, 1040, e) - 110 * math.sin(math.pi * e); mail(L, int(ex), int(ey), int(lerp(90, 128, e)), (255, 240, 190), DG, 6)
    if pm > 0.02: rrect(L, 170, 665 + int((1 - pm) * 20), 910, 795 + int((1 - pm) * 20), 40, fill=DG); lab(540, 732 + int((1 - pm) * 20), "Mitschreiben? Nein.", 74, WHITE, pm, DG)
    elif ta > tb + 0.4: lab(540, 730, "Elternbrief oder Folien", 72, DG, ease((ta - tb - 0.4) / 0.25), WAND)
    return L
def f5(L):
    ta = A.TA; bg = DG; lab(540, 225, "Wie lange dauert deiner?", 80, WHITE, 1, bg)
    cv2.circle(L, (540, 480), 178, (30, 94, 77), -1, AA); clock(L, 540, 480, 178, -90 + (ta + 0.4) * 150, 150 + (ta + 0.4) * 12.5, GOLD, 16)
    hell = int(max(ta, 0) / 0.42) % 3
    for k, (x, s, g) in enumerate(((195, "1 Std?", 66), (540, "2 Std?", 66), (885, "Open End?", 56))):
        on = k == hell; c = GOLD if on else (30, 94, 77); rrect(L, x - 160, 695, x + 160, 805, 40, fill=c, line=GOLD, th=7); lab(x, 752, s, g, DG if on else WHITE, 1, c)
    blase(L, 24, 830, 420, 925, 175, WHITE, MINT, 6, 30); lab(222, 879, "Haben Sie kurz?", 46, DG, 1, WHITE)
    gesicht(L, 210, 1098 - int(8 * abs(math.sin(ta * 4))), 105, ELT[0], "froh"); gesicht(L, 370, 1098 - int(8 * abs(math.sin(ta * 4 + 1))), 105, ELT[1], "froh")
    gesicht(L, 800, 1098, 105, MINT, "neutral" if ta < 0.8 else "froh", -1)
    return L
F = umbau.Film(A, [21, 8, 11, 13, 10], ["ELTERNABEND", "TIPP 1", "TIPP 2", "TIPP 3", "UND BEI DIR?"], dark={21, 10},
    scenes={21: f1, 8: f2, 11: f3, 13: f4, 10: f5}, farbe={8: WAND, 11: WAND, 13: WAND},
    boden={21: (1112, BODEND), 10: (1155, BODEND), 8: (1112, BODENH), 13: (1122, BODENH)},
    subs={21: gruppen(21, [2, 3, 2, 2, 1]), 8: gruppen(8, [4, 4, 3, 3, 3, 2]), 10: gruppen(10, [4, 1]), 11: gruppen(11, [4, 5, 4, 6]), 13: gruppen(13, [3, 3, 2, 3, 2, 2])},
    audio=AUDIO, sanft=True, endtail=0.55, musik=0.0 if MUSIK == "ohne" else 0.042, musikdatei="musik_beat.mp3", musikende=10,
    sfx=[(8, T(8, "Termin"), "mouse-click", 0.25), (11, T(11, "nur"), "whip", 0.25), (13, T(13, "Elternbrief") - 0.2, "page-turn", 0.3)])
F.coverzeit = 3.7
if __name__ == "__main__": umbau.main(F)
