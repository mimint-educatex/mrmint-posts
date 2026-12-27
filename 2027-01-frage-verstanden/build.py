import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from mrmint_mint2 import *
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
P = Post(total=8, kicker_base="Unterricht")

def nlines(s, f, mw=TEXT_W):
    return len(wrap(ImageDraw.Draw(Image.new("RGB", (10, 10))), s, f, mw))

def big(kicker, headline, problem, label, solution):
    img, d = P._frame(kicker, False)
    h = nlines(headline, HEAD(100)) * 112 + 34 + nlines(problem, BODY(50)) * 68 + 64 + 106 + nlines(solution, BODY(50), TEXT_W - 80) * 66
    y = max(230, min(400, 230 + (900 - h) * 2 // 3))
    y = P.text(d, y, headline, HEAD(100), INK, 112, maxlines=3)
    y = P.text(d, y + 34, problem, BODY(50), GREY, 68, maxlines=4)
    y = P.panel(d, y + 64, label, solution, size=50)
    P.done(img, d, y)

img, d, y = P.cover("Check statt Hoffnung", "„Verstanden?“ ist die nutzloseste Frage im Unterricht.",
    "5 Fragen, die dir zeigen, wer es wirklich kann.")
P.sticker(img, y, "tipp"); P.done(img, d, y, dark=True)

# Problem-Slide: Zitat-Stil statt Panel
img, d = P._frame("Das Problem", False)
y = P.text(d, 300, "Wer es kann, nickt. Wer es nicht kann, nickt auch.", HEAD(100), INK, 104, maxlines=4)
d.rectangle([M, y + 40, M + 120, y + 48], fill=MINT)
y = P.text(d, y + 100, "Niemand will vor der ganzen Klasse der Einzige sein, der Nein sagt. Du erfährst es erst in der Arbeit.", BODY(50), GREY, 64, maxlines=5)
P.done(img, d, y)

big("Frage 1 von 5", "Zeig es mit den Fingern",
    "Du schreibst drei mögliche Ergebnisse an die Tafel. Alle zeigen gleichzeitig. Du siehst sofort, wie viele danebenliegen.",
    "Sag", "„Auf drei zeigt ihr mit den Fingern, welches Ergebnis stimmt. Eins, zwei, drei.“")
big("Frage 2 von 5", "Lass sie aufschreiben",
    "Keiner kann sich verstecken, und keiner wird vorgeführt, weil alle gleichzeitig zeigen.",
    "Sag", "„Schreib dein Ergebnis auf einen Zettel. Auf drei hebt ihr ihn hoch.“")
big("Frage 3 von 5", "Frag nach dem Warum",
    "Ein richtiges Ergebnis kann abgeschrieben sein. Eine Erklärung nicht.",
    "Sag", "„Erklär deinem Nachbarn in einem Satz, warum.“ Beim Rundgang hörst du, wo es hakt.")
big("Frage 4 von 5", "Bau einen Fehler ein",
    "Rechne vorne bewusst falsch. Wer den Fehler findet, hat das Verfahren verstanden. Gut als Sicherung am Stundenende.",
    "Sag", "„In meiner Rechnung steckt ein Fehler. Finde ihn.“")
big("Frage 5 von 5", "Frag nach dem Stolperstein",
    "So muss niemand zugeben, dass er selbst nicht weiterkommt.",
    "Sag", "„Wo würde man bei dieser Aufgabe am ehesten hängenbleiben?“")

img, d, y = P.end("Check statt Hoffnung", "Ab morgen fragst du anders.",
    "Speichern, dann hast du die Sätze morgen in der Stunde zur Hand.")
y = P.text(d, y + 50, "Welche Frage probierst du zuerst? Schreib die Nummer, 1 bis 5.", BODY(44, "SemiBold"), MINT, 60, maxlines=3)
P.done(img, d, y, dark=True)
P.save(HERE, prefix="vf")
if "--reel" in sys.argv: P.reel(HERE)
print("ok")
