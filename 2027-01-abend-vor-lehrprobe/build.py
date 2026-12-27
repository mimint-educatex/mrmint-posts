import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from mrmint_mint2 import *
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
P = Post(total=8, kicker_base="Referendariat")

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

img, d, y = P.cover("Abend vor der Lehrprobe", "Morgen ist Lehrprobe. Leg jetzt alles weg.",
    "6 Dinge, die am Abend davor wirklich helfen.")
P.sticker(img, y, "tipp"); P.done(img, d, y, dark=True)

big("Tipp 1 von 6", "Am Vorabend wird nichts mehr gebaut",
    "Prüfern ist egal, ob das Kästchen auf dem Arbeitsblatt bündig sitzt. Aufbau und Inhalt zählen.",
    "So geht's besser", "Das Material ist spätestens am Tag davor fertig. Am Vorabend wird nur noch gepackt.")
big("Tipp 2 von 6", "Schreib alles auf",
    "Wer abends im Kopf durchgeht, ob alles da ist, liegt später wach.",
    "Deine Liste für morgen", "Kopien gezählt. Ersatzstift für die Tafel. Ladekabel. Schlüssel für den Fachraum.")
big("Tipp 3 von 6", "Früh Schluss, früh aufstehen",
    "Wer um 23 Uhr noch am Entwurf feilt, steht morgen müde vor der Klasse.",
    "Lieber so", "Laptop zu, ruhiger Abend. Fehlt dir noch Zeit, stell den Wecker früher, statt länger aufzubleiben.")
big("Tipp 4 von 6", "Die Klasse will, dass es klappt",
    "Mit guter Beziehung tun Schüler viel dafür, dass die Stunde gelingt.",
    "Ein Satz am Tag davor", "„Morgen sind Gäste da. Ich zähle auf euch.“")
big("Tipp 5 von 6", "Die Prüfer sind auch nur Menschen",
    "Sie wollen nicht erwischen. Sie wollen sehen, was du kannst.",
    "Wenn etwas schiefgeht", "Nicht erstarren, umplanen. Das wurde mir im Unterrichtsbesuch hoch angerechnet.")
big("Tipp 6 von 6", "Am schlimmsten sind die Sekunden davor",
    "Vor dem ersten Satz. Danach kommst du in den Flow.",
    "Dein Start", "Lern nur den ersten Satz auswendig. Alles danach trägt dich der Ablauf.")

img, d, y = P.end("Abend vor der Lehrprobe", "Danach fühlt es sich bombastisch an.",
    "Gib dein Bestes. Mehr kannst du nicht beeinflussen. Speichern, dann hast du die Liste am Vorabend zur Hand.")
y = P.text(d, y + 50, "Welcher Tipp fällt dir am schwersten? Schreib die Nummer.", BODY(44, "SemiBold"), MINT, 60, maxlines=3)
P.done(img, d, y, dark=True)
P.save(HERE, prefix="av")
if "--reel" in sys.argv: P.reel(HERE)
print("ok")
