import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from mrmint_mint2 import *
HERE = os.path.dirname(os.path.abspath(__file__))
P = Post(total=7, kicker_base="Bildungspolitik")

img, d, y = P.cover("Umfrage", "Arbeitszeit erfassen: Dafür oder dagegen?", "Forsa hat 1.056 Lehrkräfte gefragt. Die Gründe sind spannender als die Zahl.")
P.sticker(img, y, "inspiration"); P.done(img, d, y, dark=True)

def big(kicker, headline, label, body, hs=104, bs=50, top=380, maxl=5):
    img, d = P._frame(kicker, False)
    y = P.text(d, top, headline, HEAD(hs), INK, hs + 12, maxlines=3)
    d.rectangle([M, y + 50, M + 120, y + 58], fill=MINT)
    d.text((M, y + 110), label, font=BODY(30, "SemiBold"), fill=MINT)
    y = P.text(d, y + 165, body, BODY(bs, "Medium"), GREY, bs + 18, maxlines=maxl)
    P.done(img, d, y)

# 2 Zahl
img, d = P._frame("Die Zahl", False)
d.text((M, 380), "55 %", font=HEAD(210), fill=MINT)
y = P.text(d, 640, "wollen eine verpflichtende Arbeitszeiterfassung.", HEAD(76), INK, 90, maxlines=3)
y = P.text(d, y + 50, "34 % sind dagegen, 11 % unentschlossen. Befragt im September 2026, im Auftrag der Robert Bosch Stiftung.", BODY(40, "Medium"), GREY, 58, maxlines=4)
P.done(img, d, y)

big("Pro", "Endlich sichtbar", "DAS SAGEN DIE BEFÜRWORTER",
    "70 % von ihnen nennen als wichtigsten Grund: Man sieht, wie viel wirklich gearbeitet wird. Dazu kommen mehr Gerechtigkeit im Kollegium (23 %) und Gesundheitsschutz (15 %).", hs=100, bs=46)

big("Contra", "Lässt sich das messen?", "DAS SAGEN DIE GEGNER",
    "40 % von ihnen bezweifeln, dass sich Lehrerarbeit verlässlich messen lässt. Mehr Bürokratie fürchten 23 %, mehr Kontrolle und Misstrauen 21 %.", hs=100, bs=46)

big("Was Aufzeichnungen zeigen", "Mehr als Unterricht", "SPIEGEL-REPORTAGE, NICHT REPRÄSENTATIV",
    "Eine Grundschullehrerin aus Baden-Württemberg schrieb sechs Wochen lang mit: 41,8 bis 47,1 Stunden pro Woche, also 114 bis 129 % ihres Solls. Bei drei der porträtierten Lehrkräfte lag der Unterrichtsanteil bei 33 bis 44 %.", hs=88, bs=42, top=330, maxl=7)

img, d = P._frame("Einordnung", False)
y = P.text(d, 330, "Beide Seiten haben einen Punkt", HEAD(88), INK, 100, maxlines=3) + 50
y = P.quote(d, y, "Erfassen macht Arbeit sichtbar. Entlasten tut erst, was danach passiert.", size=46) + 30
y = P.text(d, y, "Der VBE sagt es ähnlich: Erfassung ergibt nur mit verbindlichen Entlastungsmaßnahmen Sinn.", BODY(38, "Medium"), GREY, 54, maxlines=4)
P.done(img, d, y)

img, d, y = P.end("Bildungspolitik", "Dafür oder dagegen?", "Schreib deine Meinung in die Kommentare und schick den Post an eine Kollegin, die anders denkt.")
P.done(img, d, y, dark=True)

P.save(HERE, prefix="az")
if "--reel" in sys.argv: P.reel(HERE)
print("ok")
