import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from mrmint_mint2 import *
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
P = Post(total=8, kicker_base="Referendariat")

def lines(s, f, mw=TEXT_W):
    return len(wrap(ImageDraw.Draw(Image.new("RGB", (10, 10))), s, f, mw))

def trap(kicker, headline, problem, label, solution):
    img, d = P._frame(kicker, False)
    h = lines(headline, HEAD(92)) * 104 + 34 + lines(problem, BODY(44)) * 62 + 64 + 106 + lines(solution, BODY(48), TEXT_W - 80) * 64
    y = max(180, min(340, 180 + (960 - h) * 2 // 3))
    y = P.text(d, y, headline, HEAD(92), INK, 104, maxlines=3)
    y = P.text(d, y + 34, problem, BODY(44), GREY, 62, maxlines=3)
    y = P.panel(d, y + 64, label, solution, size=48)
    P.done(img, d, y)

img, d, y = P.cover("Nach der Lehrprobe", "„Wie ist es gelaufen?“ Sag jetzt nicht „Ganz gut“.",
    "6 Fallen in der Reflexion und Sätze, die stattdessen tragen.")
P.sticker(img, y, "tipp"); P.done(img, d, y, dark=True)

trap("Falle 1 von 6", "„Eigentlich ganz gut.“",
     "Damit hast du nichts gesagt. Und andere bestimmen, worüber ihr redet.",
     "Sag stattdessen", "„Mein Ziel war ... Das hat zum großen Teil geklappt. Über zwei Stellen möchte ich sprechen.“")
trap("Falle 2 von 6", "Du erzählst die Stunde nach",
     "Alle waren dabei. Niemand braucht eine Zusammenfassung.",
     "So geht's besser", "Eine Stelle, die getragen hat, und eine, die gehakt hat. Jeweils: Was war zu sehen? Warum? Was wäre die Alternative?")
trap("Falle 3 von 6", "„Die haben das verstanden.“",
     "Darauf folgt schnell die Frage: Woran siehst du das?",
     "Beleg statt Gefühl", "„In der Sicherung hat Gruppe 2 den Fehler selbst erklärt.“ Merk dir dafür schon in der Stunde zwei Schülersätze.")
trap("Falle 4 von 6", "„Heute waren sie anders als sonst.“",
     "Selbst wenn es stimmt, klingt es nach Ausrede.",
     "Sag stattdessen", "„Ich hatte mit mehr Beteiligung gerechnet. Nächstes Mal lasse ich sie erst zu zweit reden.“")
trap("Falle 5 von 6", "„Das wollte ich mal ausprobieren.“",
     "Gefragt ist, warum die Methode zu dieser Klasse und diesem Ziel passt.",
     "Sag stattdessen", "„Viele trauen sich im Plenum wenig. Zu zweit probieren sie ihre Antwort erst aus.“")
trap("Falle 6 von 6", "„Ich würde alles anders machen.“",
     "Oder „nichts“. Beides klingt, als hättest du nicht hingeschaut.",
     "Eine Änderung mit Grund", "„Den Auftrag schreibe ich an die Tafel, weil drei Gruppen nachfragen mussten.“")

img, d = P._frame("Referendariat · Spickzettel", True)
y = P.text(d, 200, "Dein Spickzettel für danach", HEAD(96), WHITE, 108, maxlines=3) + 64
for i, t in enumerate(["Ziel erreicht? Mit Beleg.", "Was hat getragen?", "Was änderst du, und warum?"], 1):
    d.text((M, y - 6), str(i), font=HEAD(68), fill=MINT)
    y = P.text(d, y, t, BODY(50, "Medium"), WHITE, 66, mw=TEXT_W - 80, x=M + 80) + 44
y = P.text(d, y + 34, "Speichern für den Abend vor der Lehrprobe.", BODY(42), ON_DARK, 60)
y = P.text(d, y + 30, "Welche Falle kennst du? Schreib die Nummer.", BODY(44, "SemiBold"), MINT, 60)
P.done(img, d, y, dark=True)
P.save(HERE, prefix="rf")
if "--reel" in sys.argv: P.reel(HERE)
print("ok")
