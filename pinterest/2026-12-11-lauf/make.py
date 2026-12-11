import sys; sys.path.insert(0, "../../tools")
from pin_lib import mockup, nutzen, einblick
S = "src/"

mockup(S+"prozsatz.pdf", [1, 2, 3], "MATHE · PROZENTRECHNUNG", "Prozentsatz",
       "Mit dem Prozentstreifen berechnen", ["4 Seiten", "3 Aufgabenblöcke", "mit Lösung"],
       "Prozente anschaulich üben", "out/prozentsatz_a_mockup.jpg")
nutzen(S+"prozwert.pdf", "MATHE · PROZENTRECHNUNG", "Prozentwert", "berechnen", (1, (20, 30, 575, 380)),
       ["Prozentstreifen beschriften", "Mit Tabelle und Dreisatz", "Mit der Formel W = G · p%", "Lösung auf Seite 3 bis 5"],
       "5 Seiten mit Lösung", "out/prozentwert_b_nutzen.jpg")
einblick(S+"relais.pdf", [1, 2, 3], ["Aufgaben", "Fragen", "Lösung"], "TECHNIK · ELEKTROTECHNIK", "Relais",
         "Steuerstromkreis und Arbeitsstromkreis", ["3 Seiten", "5 Aufgaben", "mit Lösung"],
         "Das Relais verstehen", "out/relais_c_einblick.jpg", dy=70)
mockup(S+"stromkreis.pdf", [1, 2, 3], "TECHNIK · ELEKTROTECHNIK", "Stromkreis",
       "Aufbau und Kurzschluss", ["3 Seiten", "6 Abschnitte", "mit Lösung"],
       "Stromkreis sicher erklären", "out/stromkreis_a_mockup.jpg")
mockup(S+"energie.pdf", [1, 2, 3], "TECHNIK · ENERGIETECHNIK", "Energiespar-\nhäuser",
       "Passivhaus, Nullenergiehaus, Plusenergiehaus", ["3 Seiten", "6 Fragen", "Musterlösung"],
       "Bauen und Energie sparen", "out/energiesparhaeuser_a_mockup.jpg")
nutzen(S+"codierung.pdf", "INFORMATIK · SEK I", "Codes im\nAlltag", "verstehen", (1, (20, 100, 575, 440)),
       ["Passwort, Datenbank, Zeichensystem", "Eiercode und Morsecode", "Codes zuordnen", "4 Seiten mit Lösung"],
       "Codierung im Alltag", "out/codierung_b_nutzen.jpg")
einblick(S+"bautechnik.pdf", [1, 3, 4], ["Text", "Lösung", "Biegung"], "TECHNIK · BAUTECHNIK", "Lasten und\nKräfte",
         "Eigenlasten, Druckkraft, Zugkraft", ["4 Seiten", "8 Fragen", "mit Lösung"],
         "Kräfte am Gebäude", "out/lasten_c_einblick.jpg", dy=70)
nutzen(S+"fehler.pdf", "TECHNIK · ELEKTROTECHNIK", "Fehlersuche", "in Schaltungen", (1, (20, 40, 575, 410)),
       ["Typische Fehlerquellen", "Messen mit dem Multimeter", "Checkliste zur Fehlersuche", "Lösung auf Seite 3"],
       "3 Seiten mit Lösung", "out/fehlersuche_b_nutzen.jpg")
einblick(None, [(S+"darlington.pdf", 1), (S+"kondensator.pdf", 1), (S+"einheitenueb.pdf", 3)], ["Darlington", "Kondensator", "Lösung"],
         "TECHNIK · KLASSE 9 UND 10", "Elektro-\ntechnik", "Materialpaket Unterrichtsreihe",
         ["über 10 Materialien", "gestuft", "mit Lösungen"], "Elektrotechnik komplett", "out/elektro_paket_c_einblick.jpg", dy=70)
mockup(None, [(S+"codwie.pdf", 1), (S+"codierung.pdf", 1), (S+"codwie.pdf", 3)], "INFORMATIK · KLASSE 7", "Informatik",
       "Materialpaket komplette Einheit", ["14 Materialien", "Klasse 7", "mit Lösungen"],
       "Informatik Klasse 7 planen", "out/info7_paket_a_mockup.jpg")
