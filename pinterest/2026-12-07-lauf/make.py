import sys; sys.path.insert(0, "../../tools")
from pin_lib import mockup, nutzen, einblick
S = "src/"

mockup(None, [(S+"daemm.pdf", 1), (S+"grid.pdf", 1), (S+"lasten.pdf", 2)], "TECHNIK · KLASSE 9", "Energie und\nBautechnik",
       "Materialpaket mit Antrieben", ["15 Materialien", "mit Lösungen", "Klasse 9"],
       "Technik Klasse 9 planen", "out/technik9_paket_a_mockup.jpg")
nutzen(S+"bruch.pdf", "MATHE · KLASSE 5 UND 6", "Bruchrechnen", "wiederholen", (1, (28, 112, 570, 400)),
       ["Erweitern und kürzen", "Addieren und subtrahieren", "Multiplizieren, dividieren", "4 Materialien mit Lösungen"],
       "Materialpaket Brüche", "out/bruch_paket_b_nutzen.jpg")
einblick(None, [(S+"b2.pdf", 1), (S+"b3.pdf", 1), (S+"bf.pdf", 1)], ["Zweite", "Dritte", "Faktor"], "MATHE · KLASSE 8", "Binomische\nFormeln",
         "Materialpaket zum Einführen und Üben", ["5 Materialien", "gestuft", "mit Lösungen"],
         "Terme sicher umformen", "out/binom_paket_c_einblick.jpg", dy=70)
mockup(S+"vier.pdf", [1, 2, 3], "MATHE · GEOMETRIE", "Vierecks-\narten",
       "erkennen, benennen und zeichnen", ["7 Vierecke", "5 Aufgaben", "mit Lösung"],
       "Eigenschaften verstehen", "out/vierecksarten_a_mockup.jpg")
nutzen(S+"beleuchtet.pdf", "PHYSIK · OPTIK", "Reflexion und", "Streuung", (1, (20, 560, 578, 830)),
       ["Warum sehen wir Dinge?", "Absorption und Durchlassen", "Begriffe zu Bildern ordnen", "Lösung auf Seite 2"],
       "2 Seiten mit Lösung", "out/streuung_b_nutzen.jpg")
nutzen(S+"finster.pdf", "PHYSIK · OPTIK", "Sonnen- und", "Mondfinsternis", (1, (18, 525, 578, 828)),
       ["Kernschatten, Halbschatten", "Infotext zum Lesen", "3 Fragen und 2 Bilder", "Lösung auf Seite 2"],
       "2 Seiten mit Lösung", "out/finsternis_b_nutzen.jpg")
mockup(S+"bohrer.pdf", [1, 2, 3], "TECHNIK · BOHREN", "Bohrerarten",
       "Welcher Bohrer wofür?", ["6 Fragen", "mit Lösung", "4 Seiten"],
       "Bohren sicher verstehen", "out/bohrerarten_a_mockup.jpg")
einblick(S+"werkz.pdf", [1, 2, 3], ["Übersicht", "Aufgaben", "Lösung"], "TECHNIK · KLASSE 8", "Werkzeuge\nMetall",
         "Welches Werkzeug brauchst du?", ["Fotokarten", "3 Seiten", "mit Lösung"],
         "Metallbearbeitung", "out/werkzeuge_c_einblick.jpg", dy=70)
nutzen(S+"gestik.pdf", "INFORMATIK · MEDIEN", "Kommunikation", "verstehen", (1, (28, 95, 570, 390)),
       ["Mimik, Gestik, Tonfall", "Mündlich und schriftlich", "6 Fragen zum Text", "Lösung auf Seite 2"],
       "2 Seiten mit Lösung", "out/kommunikation_b_nutzen.jpg")
mockup(S+"urheber.pdf", [1, 2, 3], "MEDIENBILDUNG · KLASSE 5", "Urheberrecht",
       "Darf ich dieses Bild benutzen?", ["3 Seiten", "Wahr/Falsch", "mit Lösung"],
       "Bilder richtig nutzen", "out/urheberrecht_a_mockup.jpg")
