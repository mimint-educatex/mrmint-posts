import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from mrmint_mint2 import *
HERE = os.path.dirname(os.path.abspath(__file__))
P = Post(total=8, kicker_base="Lehrerzimmer")
img, d, y = P.cover("Teil 1", "Diese Typen gibt es in jedem Lehrerzimmer", "Sechs Kolleginnen und Kollegen, die du sofort erkennst.")
P.sticker(img, y, "inspiration"); P.done(img, d, y, dark=True)

def big(kicker, headline, label, body):
    img, d = P._frame(kicker, False)
    y = P.text(d, 380, headline, HEAD(104), INK, 116, maxlines=3)
    d.rectangle([M, y + 50, M + 120, y + 58], fill=MINT)
    d.text((M, y + 110), label, font=BODY(30, "SemiBold"), fill=MINT)
    y = P.text(d, y + 165, body, BODY(50, "Medium"), GREY, 68, maxlines=4)
    P.done(img, d, y)

items = [
 ("Das Kopierer-Genie", "7:25 Uhr, Papierstau. Alle schauen ratlos. Ein Griff, zwei Klappen, läuft wieder."),
 ("Die Tassen-Polizei", "Weiß genau, wessen Tasse seit drei Wochen in der Spüle steht. Der Zettel am Schrank ist auch von ihr."),
 ("Der Reply-All-Typ", "Antwortet auf jede Rundmail an das ganze Kollegium. Meistens nur mit: „Danke!“"),
 ("Der Stammplatz", "Sitzt seit Jahren auf demselben Stuhl. Neue Referendare merken das spätestens am ersten Tag."),
 ("Das Planungswunder", "Hat die Klassenarbeiten bis Ostern terminiert. Fragt freundlich, ob du auch schon so weit bist."),
 ("Der Kuchen-Mensch", "Bringt ohne Anlass Kuchen mit. Alle lieben ihn. Keiner weiß, wann er den gebacken hat."),
]
for i, (h, b) in enumerate(items, 1):
    big(f"Typ {i} von 6", h, "ERKENNUNGSZEICHEN", b)
img, d, y = P.end("Lehrerzimmer · Teil 1", "Welcher Typ bist du?", "Schick den Post an die Kollegin, die sofort weiß, wer gemeint ist.", next_part="Teil 2: Typen in der Konferenz")
P.done(img, d, y, dark=True)
P.save(HERE, prefix="lz")
if "--reel" in sys.argv: P.reel(HERE)
print("ok")
