import sys; sys.path.insert(0, "../../tools")
from pin_lib import mockup, nutzen, einblick
S = "src/"

mockup(None, [(S+"sensor.pdf", 3), (S+"dunkel.pdf", 2), (S+"darl.pdf", 1)], "TECHNIK · ELEKTRONIK", "Materialpaket\nTransistor",
       "Dunkelschaltung, Sensoren, Darlington", ["3 Materialien", "mit Lösungen", "Sensoren"],
       "Transistorschaltung verstehen", "out/transistor_paket_a_mockup.jpg")
nutzen(S+"binom1.pdf", "MATHE · TERME", "Erste\nbinomische", "Formel üben", (1, (20, 100, 575, 385)),
       ["Merkkasten mit Beispiel", "Lücken füllen", "Hilfen werden weniger", "Lösung auf Seite 2"],
       "2 Seiten mit Lösung", "out/binom1_b_nutzen.jpg")
nutzen(S+"linsen.pdf", "PHYSIK · OPTIK", "Linsenkamera", "Scharfes Bild", (1, (25, 548, 575, 838)),
       ["Infotext zur Sammellinse", "4 Verständnisfragen", "Abbildung zum Strahlengang", "Lösung auf Seite 2"],
       "2 Seiten mit Lösung", "out/linsenkamera_b_nutzen.jpg")
mockup(S+"tmult.pdf", [1, 3, 5], "MATHE · KLASSE 7 BIS 9", "Terme\nmultiplizieren",
       "und dividieren, differenziert", ["4 Stufen", "Experten", "mit Lösungen"],
       "Variablen sicher rechnen", "out/terme_mult_a_mockup.jpg")
nutzen(S+"binaer.pdf", "INFORMATIK · ZAHLEN", "Binärsystem", "umrechnen", (1, (28, 95, 570, 412)),
       ["Infotext mit Stellenwerttafel", "8 Zahlen in Binärzahlen", "8 Binärzahlen zurück", "Lösung auf Seite 2"],
       "2 Seiten mit Lösung", "out/binaer_b_nutzen.jpg")
einblick(None, [(S+"taus.pdf", 1), (S+"tklam.pdf", 1), (S+"tgem.pdf", 1)], ["Mal", "Klammern", "Gemischt"], "MATHE · KLASSE 7 BIS 9", "Terme\nvereinfachen",
         "Materialpaket, differenziert", ["5 Materialien", "4 Stufen", "mit Lösungen"],
         "Terme Schritt für Schritt", "out/terme_paket_c_einblick.jpg", dy=70)
nutzen(S+"holz.pdf", "TECHNIK · KLASSE 7", "Werkstoff\nHolz", "Warum arbeitet es?", (1, (28, 62, 570, 372)),
       ["Maserung und Faserrichtung", "Laubholz und Nadelholz", "6 Fragen zum Text", "Lösung auf Seite 2"],
       "2 Seiten mit Lösung", "out/holz_b_nutzen.jpg")
einblick(S+"sehen.pdf", [1, 2, 3], ["Text", "Versuch", "Lösung"], "PHYSIK · OPTIK", "Auge und\nSehen",
         "Wie das Gehirn mitsieht", ["3 Seiten", "5 Fragen", "mit Lösung"],
         "Wahrnehmung verstehen", "out/sehen_c_einblick.jpg", dy=70)
einblick(None, [(S+"p1.pdf", 3), (S+"p2.pdf", 3), (S+"p3.pdf", 3)], ["Satz", "Formel", "Wert"], "MATHE · PROZENTRECHNUNG", "Materialpaket\nProzente",
         "Üben mit dem Prozentstreifen", ["7 Materialien", "Dreisatz", "mit Lösungen"],
         "Prozentrechnen anschaulich", "out/prozent_paket_c_einblick.jpg", dy=70)
nutzen(S+"medien.pdf", "INFORMATIK · MEDIEN", "Digitale\nMedien", "sinnvoll nutzen", (1, (28, 30, 570, 325)),
       ["Aktive und passive Nutzung", "5 Fragen zum Text", "Bildschirmzeit reflektieren", "Lösung auf Seite 2"],
       "2 Seiten mit Lösung", "out/medien_b_nutzen.jpg")
