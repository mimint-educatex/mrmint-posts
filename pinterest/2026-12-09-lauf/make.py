import sys; sys.path.insert(0, "../../tools")
from pin_lib import mockup, nutzen, einblick
S = "src/"
mockup(S+"schalt.pdf", [1, 2, 4], "TECHNIK · ELEKTROTECHNIK", "Schaltzeichen",
       "17 Bauteile und ihre Symbole", ["5 Seiten", "17 Bauteile", "mit Lösung"],
       "Schaltpläne lesen lernen", "out/schaltzeichen_a_mockup.jpg")
nutzen(S+"grid.pdf", "TECHNIK · STROMNETZ", "Smart Grid", "erklärt", (1, (28, 95, 570, 400)),
       ["Erzeuger, Speicher, Verbraucher", "Smart Meter und Netzleitstelle", "8 Aufgaben zum Text", "Lösung auf Seite 3"],
       "3 Seiten mit Lösung", "out/smartgrid_b_nutzen.jpg")
einblick(S+"daemm.pdf", [1, 2, 3], ["Text", "Fragen", "Lösung"], "TECHNIK · ENERGIETECHNIK", "Wärme-\ndämmung",
         "U-Wert, Dämmstoffe, Thermografie", ["3 Seiten", "6 Fragen", "Musterlösung"],
         "Energie im Haus sparen", "out/waermedaemmung_c_einblick.jpg", dy=70)
mockup(S+"einh.pdf", [1, 2, 3], "TECHNIK · ELEKTROTECHNIK", "Einheiten\numrechnen",
       "Volt, Ampere und Ohm umrechnen", ["12 Aufgaben", "3 Blöcke", "mit Lösung"],
       "Sicher umrechnen", "out/einheiten_a_mockup.jpg")
mockup(S+"be1.pdf", [1, 2, 3], "PHYSIK · OPTIK", "Sammellinse",
       "Bild mit drei Strahlen konstruieren", ["4 Seiten", "3 Strahlen", "mit Lösung"],
       "Bildentstehung zeichnen", "out/sammellinse_bild_a_mockup.jpg")
nutzen(S+"teil_loesung.pdf", "MATHE · TEILBARKEIT", "Teilbarkeits-\nregeln", "kombinieren", (1, (20, 60, 575, 330)),
       ["Regeln für 6, 12, 15, 18", "Quersumme und Endstellen", "Übungen auf 3 Niveaus", "Lösung auf Seite 3 und 4"],
       "4 Seiten mit Lösung", "out/teilbarkeit_ab5_b_nutzen.jpg")
einblick(None, [(S+"t1.pdf", 1), (S+"t4.pdf", 1), (S+"t7.pdf", 1)], ["Teiler", "Quersumme", "Test"], "MATHE · TEILBARKEIT", "Teilbarkeits-\nregeln",
         "Materialpaket mit Test und Lösungen", ["7 Materialien", "3 Niveaus", "mit Lösungen"],
         "Teilbarkeit sicher üben", "out/teilbarkeit_paket_c_einblick.jpg", dy=70)
nutzen(S+"bg.pdf", "MATHE · GLEICHUNGEN", "Bruch-\ngleichungen", "lösen", (1, (20, 95, 575, 340)),
       ["Definitionsmenge bestimmen", "Mit dem Nenner multiplizieren", "Schritt für Schritt lösen", "Lösung auf Seite 2"],
       "2 Seiten mit Lösung", "out/bruchgleichungen_b_nutzen.jpg")
mockup(S+"ds.pdf", [1, 2, 3], "MEDIENBILDUNG · KLASSE 5", "Datenschutz",
       "Welche Daten sind privat?", ["3 Seiten", "Wahr/Falsch", "mit Lösung"],
       "Persönliche Daten schützen", "out/datenschutz_a_mockup.jpg")
einblick(S+"speicher.pdf", [1, 2, 3], ["Text", "Tabelle", "Lösung"], "INFORMATIK · SEK I", "Speicher-\nmedien",
         "USB, SD, HDD, SSD und Cloud", ["3 Seiten", "5 Medien", "mit Lösung"],
         "Speichermedien vergleichen", "out/speichermedien_c_einblick.jpg", dy=70)
