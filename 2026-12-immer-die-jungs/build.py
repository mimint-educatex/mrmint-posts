import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from mrmint_mint2 import *
HERE = os.path.dirname(os.path.abspath(__file__))
P = Post(total=7, kicker_base="Lehreralltag")

img, d, y = P.cover("Schubladen", "„Immer die Jungs.“", "Sagst du das auch? Und was macht der Satz mit Kindern?")
P.sticker(img, y, "inspiration"); P.done(img, d, y, dark=True)

img, d, y = P.page("Kennst du das?", "Zwei Sätze, die schnell fallen.")
y = P.quote(d, y + 70, "„Es sind immer die Jungs, die stören.“", size=44)
y = P.quote(d, y + 60, "„Ja, aber die Mädchen sind halt brav.“", size=44)
y = P.text(d, y + 70, "Störungen muss man ansprechen. Eine Schublade ist aber etwas anderes.", BODY(34), GREY, 50)
P.done(img, d, y)

img, d, y = P.page("Was bei Jungs passieren kann", "Erwartungen wirken.",
    "In einer englischen Studie schnitten 7 bis 8 Jahre alte Jungen schlechter ab, nachdem man ihnen sagte, Jungen seien in der Schule schwächer.")
y = P.text(d, y + 50, "Und der ruhige Junge? Steckt in derselben Schublade.", BODY(36, "SemiBold"), INK, 52)
y = P.text(d, y + 40, "Quelle: Hartley & Sutton, 2013", BODY(24), GREY, 36)
P.done(img, d, y)

img, d, y = P.page("Die andere Seite", "„Brav“ legt auch Mädchen fest.")
y = P.quote(d, y + 70, "„Du bist halt fleißig.“")
y = P.quote(d, y + 50, "„Setz dich neben ihn, du bist so vernünftig.“")
y = P.quote(d, y + 50, "„Von dir hätte ich das nicht erwartet.“")
P.done(img, d, y)

img, d, y = P.page("Mädchen und MINT", "„Für ein Mädchen echt gut in Technik.“",
    "In einer Befragung trauten Lehrkräfte und Lehramtsstudierende Mädchen im Grundschulalter weniger zu als Jungen. Besonders in Technik und Informatik.")
y = P.text(d, y + 50, "Quelle: Studien des DIPF, vorgestellt 2025", BODY(24), GREY, 36)
P.done(img, d, y)

img, d, y = P.page("Zum Speichern", "Sag es anders.")
y += 50
for old, new in [("„Immer ihr Jungs!“", "„Du redest gerade rein.“"),
                 ("„Du bist halt fleißig.“", "„Dein Lösungsweg ist clever.“"),
                 ("„Du bist vernünftig, setz dich neben ihn.“", "Sitzplan nicht auf Kosten der Ruhigen planen.")]:
    y = P.text(d, y, old, BODY(30), RED, 44)
    y = P.quote(d, y + 10, new, size=36) + 48
P.done(img, d, y - 48)

img, d, y = P.end("Deine Erfahrung", "Welchen Satz hörst du öfter?",
    "„Immer die Jungs“ oder „Die Mädchen sind halt brav“? Schreib es in die Kommentare.")
P.done(img, d, y, dark=True)
P.save(HERE, prefix="jungs"); print("ok")
