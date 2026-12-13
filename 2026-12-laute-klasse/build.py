import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from mrmint_mint2 import *
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
P = Post(total=8, kicker_base="Unterricht")

def lines(s, f, mw=TEXT_W):
    return len(wrap(ImageDraw.Draw(Image.new("RGB", (10, 10))), s, f, mw))

def fix(kicker, headline, problem, label, solution):
    img, d = P._frame(kicker, False)
    h = lines(headline, HEAD(92)) * 104 + 34 + lines(problem, BODY(44)) * 62 + 64 + 106 + lines(solution, BODY(48), TEXT_W - 80) * 64
    y = max(180, min(340, 180 + (960 - h) * 2 // 3))
    y = P.text(d, y, headline, HEAD(92), INK, 104, maxlines=3)
    y = P.text(d, y + 34, problem, BODY(44), GREY, 62, maxlines=3)
    y = P.panel(d, y + 64, label, solution, size=48)
    P.done(img, d, y)

img, d, y = P.cover("Lautstärke", "Die Klasse wird laut. Und du redest lauter.",
    "6 Dinge, die mitten in der Stunde helfen.")
P.sticker(img, y, "tipp"); P.done(img, d, y, dark=True)

fix("Nummer 1 von 6", "Du rufst „Psst!“ in den Raum",
    "Das geht an alle. Also fühlt sich keiner gemeint.",
    "Ein festes Signal", "Hand hoch heißt: Hand hoch, Mund zu, Blick nach vorn. Übt es, wenn es gerade ruhig ist.")
fix("Nummer 2 von 6", "Du ermahnst quer durchs Zimmer",
    "Jetzt hat die Störung Publikum.",
    "Geh hin und sprich leise", "„Du bist bei Nummer 3. Erste Zeile. Ich schaue in zwei Minuten wieder vorbei.“")
fix("Nummer 3 von 6", "Keiner weiß, wie laut „leise“ ist",
    "Für dich heißt es flüstern. Für die Klasse: normal reden.",
    "Eine Zahl an die Tafel", "0 heißt still. 1 heißt flüstern mit dem Nachbarn. 2 heißt Gespräch in der Gruppe.")
fix("Nummer 4 von 6", "Der Auftrag war nur gesagt",
    "Nach einer Minute fragt jemand, was zu tun ist. Dann fragen alle.",
    "Vier Zeilen an die Tafel", "Was? Mit wem? Wie lange? Und was mache ich, wenn ich fertig bin?")
fix("Nummer 5 von 6", "„Das war die letzte Warnung.“",
    "Die dritte letzte Warnung glaubt dir keiner mehr.",
    "Klein, klar, sofort", "„Du kannst hier leise weiterarbeiten oder vorne am Einzelplatz. Entscheide du.“")
fix("Nummer 6 von 6", "Endlich still. Dann kommt die Predigt.",
    "Drei Minuten über Lärm, und die Unruhe ist zurück.",
    "Ein Satz, dann weiter", "„Danke. Nummer 4, los.“")

img, d = P._frame("Unterricht · Lautstärke", True)
y = P.text(d, 230, "Nimm nur eine Sache davon.", HEAD(104), WHITE, 116, maxlines=3)
d.rectangle([M, y + 44, M + 120, y + 52], fill=MINT)
y = P.text(d, y + 100, "Zieh sie zwei Wochen durch. Nicht jede passt zu jeder Klasse.", BODY(50, "Medium"), WHITE, 68)
y = P.text(d, y + 56, "Speichern für die nächste laute Stunde.", BODY(42), ON_DARK, 60)
y = P.text(d, y + 34, "Welche Nummer probierst du zuerst?", BODY(44, "SemiBold"), MINT, 60)
P.done(img, d, y, dark=True)
P.save(HERE, prefix="lk")
if "--reel" in sys.argv: P.reel(HERE)
print("ok")
