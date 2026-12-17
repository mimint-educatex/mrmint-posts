import sys; sys.path.insert(0, "../../tools")
import pin_lib
from pin_lib import mockup, nutzen, einblick
_fit = pin_lib.fit
def _klein(d, text, path, max_w, start, min_size=40):
    return _fit(d, text, path, max_w, 92 if ("\n" in text and start >= 110) else start, min_size)
pin_lib.fit = _klein
S = "src/"

mockup(S+"test.pdf", [1, 3], "MATHE · TEILBARKEIT", "Teilbarkeit\nTest",
       "Abschlusstest mit 30 Punkten", ["3 Seiten", "30 Punkte", "mit Lösung"],
       "Teilbarkeit sicher prüfen", "out/teilbarkeit_test_a_mockup.jpg")
nutzen(S+"metalle.pdf", "TECHNIK · METALL", "Eisen oder\nNE-Metall?", "unterscheiden", (1, (20, 40, 575, 420)),
       ["Stahl, Aluminium, Kupfer, Messing", "Magnetisch, rostet, leicht?", "Tabelle zum Zuordnen", "Mit Lösung"],
       "Metalle in der Werkstatt", "out/metalle_b_nutzen.jpg")
einblick(S+"reihen.pdf", [1, 2, 4], ["Schaltpläne", "Rechnen", "Lösung"], "TECHNIK · ELEKTROTECHNIK", "Reihen- und\nParallelschaltung",
         "Gesamtwiderstand berechnen", ["4 Seiten", "5 Aufgaben", "mit Lösung"],
         "Widerstände sicher berechnen", "out/reihen_parallel_c_einblick.jpg", dy=70)
nutzen(S+"licht.pdf", "PHYSIK · OPTIK", "Lichtbrechung", "verstehen", (1, (20, 90, 575, 500)),
       ["Einfallslot und Brechungswinkel", "Luft zu Glas, Glas zu Luft", "Totalreflexion erklärt", "Mit Musterlösung"],
       "Optik anschaulich", "out/lichtbrechung_b_nutzen.jpg")
mockup(S+"fuegen.pdf", [1, 3], "TECHNIK · METALL", "Fügetechniken",
       "Schrauben, Nieten, Löten, Schweißen", ["3 Seiten", "lösbar oder unlösbar", "mit Lösung"],
       "Verbindungen verstehen", "out/fuegetechniken_a_mockup.jpg")
einblick(S+"quersumme.pdf", [1, 2, 3], ["Regel", "Übungen", "Lösung"], "MATHE · TEILBARKEIT", "Quersummen-\nregeln",
         "Teilbar durch 3 und 9", ["3 Seiten", "3 Niveaus", "mit Lösung"],
         "Quersumme sicher nutzen", "out/quersumme_c_einblick.jpg", dy=70)
nutzen(S+"messschieber.pdf", "TECHNIK · MESSEN", "Messschieber", "ablesen", (2, (20, 30, 575, 400)),
       ["Nonius in drei Schritten", "Fehler finden", "Ableseübungen", "Mit Lösung"],
       "Messen mit System", "out/messschieber_ablesen_b_nutzen.jpg")
mockup(S+"kondensator.pdf", [1, 3], "TECHNIK · ELEKTROTECHNIK", "Kondensator",
       "Elko und RC-Glied verstehen", ["3 Seiten", "5 Aufgaben", "mit Lösung"],
       "Verzögerungsschaltung erklärt", "out/kondensator_a_mockup.jpg")
nutzen(S+"lochkamera.pdf", "PHYSIK · OPTIK", "Lochkamera", "erklärt", (1, (20, 90, 575, 540)),
       ["Warum steht das Bild Kopf?", "Kleines Loch, scharfes Bild", "6 Fragen zum Text", "Mit Lösung"],
       "Licht und Schatten", "out/lochkamera_b_nutzen.jpg")
einblick(S+"eva.pdf", [1, 2, 3], ["Text", "Zuordnen", "Lösung"], "INFORMATIK · GRUNDLAGEN", "EVA-Prinzip",
         "Eingabe, Verarbeitung, Ausgabe", ["3 Seiten", "5 Fragen", "mit Lösung"],
         "Computer verstehen", "out/eva_c_einblick.jpg", dy=70)
