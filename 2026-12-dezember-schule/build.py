import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from mrmint_mint2 import *
HERE = os.path.dirname(os.path.abspath(__file__))
P = Post(total=8, kicker_base="Dezember in der Schule")
img, d, y = P.cover("Erwartung und Realität", "Die ruhige Vorweihnachtszeit", "Was man sich vorstellt und was in der Schule wirklich passiert.")
P.sticker(img, y, "inspiration"); P.done(img, d, y, dark=True)

def big(kicker, headline, label, body):
    img, d = P._frame(kicker, False)
    y = P.text(d, 380, headline, HEAD(104), INK, 116, maxlines=3)
    d.rectangle([M, y + 50, M + 120, y + 58], fill=MINT)
    d.text((M, y + 110), label, font=BODY(30, "SemiBold"), fill=MINT)
    y = P.text(d, y + 165, body, BODY(50, "Medium"), GREY, 68, maxlines=4)
    P.done(img, d, y)

items = [
 ("„Im Advent wird es ruhiger.“", "Vor den Ferien will jedes Fach noch eine Arbeit schreiben. Am liebsten in derselben Woche."),
 ("„Wir basteln was Schönes.“", "28 Sterne, drei Scheren, ein Kleber ohne Deckel. Und Glitzer bis Ostern."),
 ("„Die Klasse wichtelt.“", "Zwei Kinder haben ihr Geschenk vergessen. Zum Glück liegt noch Schokolade in deiner Schublade."),
 ("„Alle sind gesund und motiviert.“", "Die halbe Klasse hustet, das Kollegium auch. Der Vertretungsplan wird jeden Morgen länger."),
 ("„Die Weihnachtsfeier wird gemütlich.“", "Wer bringt Becher mit? Wer räumt auf? Und warum ist der Akku der Musikbox leer?"),
 ("„Am letzten Tag gibt es einen Film.“", "Zwanzig Minuten Diskussion, welcher Film. Dann findet der Beamer den Laptop nicht."),
]
for i, (h, b) in enumerate(items, 1):
    big(f"Erwartung {i} von 6", h, "REALITÄT", b)
img, d, y = P.end("Dezember in der Schule", "Was gehört bei dir zum Dezember dazu?", "Schick den Post an die Kollegin, mit der du nachher den Glitzer wegmachst.")
P.done(img, d, y, dark=True)
P.save(HERE, prefix="dz")
if "--reel" in sys.argv: P.reel(HERE)
print("ok")
