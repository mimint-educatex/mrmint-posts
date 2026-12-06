import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from mrmint_mint2 import *
HERE = os.path.dirname(os.path.abspath(__file__))
P = Post(total=7, kicker_base="Unterricht")

img, d, y = P.cover("Mythos", "„Ich bin ein visueller Typ.“", "Warum Lerntypen im Unterricht kaum etwas bringen.")
P.sticker(img, y, "tipp"); P.done(img, d, y, dark=True)

def big(kicker, headline, label, body, hs=104, bs=50, top=380, maxl=5):
    img, d = P._frame(kicker, False)
    y = P.text(d, top, headline, HEAD(hs), INK, hs + 12, maxlines=3)
    d.rectangle([M, y + 50, M + 120, y + 58], fill=MINT)
    d.text((M, y + 110), label, font=BODY(30, "SemiBold"), fill=MINT)
    y = P.text(d, y + 165, body, BODY(bs, "Medium"), GREY, bs + 18, maxlines=maxl)
    P.done(img, d, y)

img, d = P._frame("Der Glaube", False)
d.text((M, 380), "97 %", font=HEAD(210), fill=MINT)
y = P.text(d, 640, "der Lehramtsstudierenden glaubten an Lerntypen.", HEAD(76), INK, 90, maxlines=3)
y = P.text(d, y + 50, "So steht es in einer Studie von 2019 (Krammer und Kollegen). Gemeint war: Man lernt besser, wenn der Unterricht zum eigenen Typ passt.", BODY(38, "Medium"), GREY, 54, maxlines=5)
P.done(img, d, y)

big("Die Forschung", "Dafür fehlen die Belege", "ÜBERBLICKSARBEIT VON 2008",
    "Pashler, McDaniel, Rohrer und Bjork haben die Studien gesichtet. Ihr Urteil: Es gibt keine ausreichende Grundlage, Lerntyp-Tests im Unterricht einzusetzen.", hs=96, bs=46)

img, d = P._frame("Was stimmt", False)
y = P.text(d, 330, "Vorlieben gibt es wirklich", HEAD(92), INK, 104, maxlines=3) + 30
d.rectangle([M, y + 20, M + 120, y + 28], fill=MINT)
y = P.text(d, y + 80, "Der eine schaut lieber ein Video, die andere liest lieber. Nur: Mit der Vorliebe lernt man nicht automatisch besser. Der Stoff entscheidet. Geometrie braucht Bilder, Aussprache braucht Hören, für jede Klasse.", BODY(44, "Medium"), GREY, 62, maxlines=7)
P.done(img, d, y)

img, d = P._frame("Besser so", False)
y = P.text(d, 300, "Mehrere Darstellungen für alle", HEAD(88), INK, 100, maxlines=3) + 40
y = P.text(d, y, "Beispiel Bruch 3/4:", BODY(40, "SemiBold"), MINT, 56) + 10
y = P.numbered(d, y, [
    "als Kreis oder Streifen zeichnen",
    "am Zahlenstrahl markieren",
    "als Rechnung 3 : 4 schreiben",
    "in eigenen Worten erklären"], size=42)
P.done(img, d, y)

big("Im Alltag", "„Ich bin eher Hörtyp.“", "MÖGLICHE ANTWORT",
    "Gut, dann erklär mir die Aufgabe laut. Und zeichne sie danach trotzdem einmal auf. Beides hilft dir, nicht nur eins.", hs=100, bs=50, maxl=5)

img, d, y = P.end("Unterricht", "Welcher Mythos hält sich bei dir?", "Schreib es in die Kommentare und schick den Post an eine Kollegin, die noch Lerntypen testet.")
P.done(img, d, y, dark=True)

P.save(HERE, prefix="lt")
if "--reel" in sys.argv: P.reel(HERE)
print("ok")
