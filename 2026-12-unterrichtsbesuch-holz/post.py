import sys, os
sys.path.insert(0, "/home/claude/mrmint-posts/tools")
from mrmint_mint2 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "post")
SOFT = (60, 110, 96)
BASE = os.environ.get("BASE") == "1"
SCENE = os.environ.get("SCENE") == "1"
P = Post(total=7)

# 1 Cover (Variante C)
img, d, y = P.cover("Aus meinem Ref · Unterrichtsbesuch", "Dein Plan kippt mitten im Besuch?", "Keine Panik. So war es bei mir.")
P.sticker(img, min(y, 900), "inspiration", size=200)
y += 60
f = BODY(32, "Medium")
d.text((M, y), "PLAN", font=BODY(24, "SemiBold"), fill=MINT); y += 40
t = "Jede Gruppe übt alle Holzverbindungen"
d.text((M, y), t, font=f, fill=(150, 175, 168)); w = d.textlength(t, font=f)
if not BASE: d.line([(M - 6, y + 22), (M + w + 6, y + 18)], fill=(225, 110, 95), width=5)
y += 80
d.text((M, y), "SPONTAN UMGEPLANT", font=BODY(24, "SemiBold"), fill=MINT); y += 40
d.text((M, y), "Expertengruppen stellen vor", font=BODY(34, "SemiBold"), fill=WHITE); y += 44
P.done(img, d, y, dark=True)

# 2 Ausgangslage
img, d, y = P.page("Die Stunde", "Technik, Holzverbindungen, Stationenarbeit.",
    "An jeder Station eine Holzverbindung. Die Gruppen sollten nacheinander alle Stationen schaffen. Für Schnelle gab es Zusatzaufgaben.")
y = P.panel(d, y + 50, "Mein Ziel", "Jede Gruppe hat am Ende jede Holzverbindung selbst gebaut.")
P.done(img, d, y)

# 3 Was schiefging + Balken
img, d, y = P.page("Was schiefging", "Das Holz war zu dick.",
    "Ich hatte zu dickes Holz gekauft. Bohren und Dübel einschlagen war für die Schüler viel schwerer als gedacht. Es fehlte schlicht die Kraft.")
if SCENE:
    P.done(img, d, y)
else:
  y += 60; x0, x1 = M, W - M
  d.text((x0, y), "PLAN", font=BODY(24, "SemiBold"), fill=MINT); y += 40
  seg = (x1 - x0 - 36) // 4
  for i, lab in enumerate(["Station 1", "Station 2", "Station 3", "..."]):
      a = x0 + i * (seg + 12)
      d.rectangle([a, y, a + seg, y + 60], outline=MINT, width=3)
      d.text((a + seg // 2, y + 30), lab, font=BODY(26, "Medium"), fill=INK, anchor="mm")
  y += 100
  d.text((x0, y), "DÜBEL-GRUPPE", font=BODY(24, "SemiBold"), fill=MINT); y += 40
  if not BASE:
      d.rectangle([x0, y, x1, y + 60], fill=MINT)
      d.text((x0 + 24, y + 30), "Eine Station, die ganzen 60 Minuten", font=BODY(28, "SemiBold"), fill=WHITE, anchor="lm")
  P.done(img, d, y + 60)

# 4 Umgeplant
img, d, y = P.page("Was ich gemacht habe", "Ich habe die Stunde umgebaut.",
    "Die Sicherung habe ich trotzdem gemacht, nur anders.")
if SCENE:
    P.done(img, d, y)
else:
    y = P.compare(d, y + 50, "GEPLANT", ["Alle bauen alles"], "SPONTAN", ["Experten stellen vor"], size=40)
    y = P.text(d, y + 40, "Jede Gruppe hat ihre Station vorgestellt. So konnten wir die Holzverbindungen trotzdem vergleichen.", BODY(34), GREY, 50)
    P.done(img, d, y)

# 5 Rueckmeldung
img, d, y = P.page("Die Rückmeldung", "Bewertet wurde nicht der Plan.",
    "Das Ziel war nicht erreicht. Trotzdem kam das in der Besprechung gut an:")
y = P.quote(d, y + 50, "Das flexible Umlenken, als die Stunde nicht lief, wurde mir hoch angerechnet.", size=42)
P.done(img, d, y)

# 6 Mitnehmen
img, d, y = P.page("Was du mitnehmen kannst", "Drei Dinge für deinen Besuch.")
y = P.numbered(d, y + 50, [
    "Was für dich fünf Minuten dauert, dauert für Schüler oft viel länger.",
    "Kippt die Stunde, plan um und rette das Wichtigste.",
    "Plane mehrere Stundenenden als Notfallplan und vermerke sie im Entwurf."], size=38)
P.done(img, d, y)

# 7 Ende
img, d, y = P.end("Und bei dir?", "Ist dir auch mal eine Stunde gekippt?", "Schreib es in die Kommentare. Und speicher dir den Post für deinen nächsten Besuch.")
P.done(img, d, y, dark=True)

P.save(OUT + ("_scene" if SCENE else "") + ("_base" if BASE else ""), prefix="holz")
