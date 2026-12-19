import sys; sys.path.insert(0, "../../tools")
import pin_lib
from pin_lib import mockup, nutzen, einblick, aufgabe, vergleich, checkliste
_fit = pin_lib.fit
def _klein(d, text, path, max_w, start, min_size=40):
    return _fit(d, text, path, max_w, 92 if ("\n" in text and start >= 110) else start, min_size)
pin_lib.fit = _klein
S = "src/"
O = "out/"
mockup(S+"oberflaeche.pdf", [1, 3], "TECHNIK · METALL", "Endkontrolle", "Oberflächenbearbeitung Metall",
       ["3 Seiten", "Prüfprotokoll", "mit Lösung"], "Erst prüfen, dann verschönern", O+"endkontrolle_a_mockup.jpg")
nutzen(S+"gepolt.pdf", "TECHNIK · ELEKTROTECHNIK", "Gepolte\nBauteile", "erkennen", (2, (20, 80, 575, 330)),
       ["Gepolt oder ungepolt?", "Kathode der LED finden", "Schwellenspannung 0,7 V", "Mit Lösung"],
       "Bauteile richtig anschließen", O+"gepolte_bauteile_b_nutzen.jpg")
einblick(S+"elko.pdf", [1, 2, 3], ["Modell", "Aufgaben", "Schaltung"], "TECHNIK · ELEKTROTECHNIK", "Elko\nVerzögerung",
         "Ein- und Ausschalten verzögern", ["5 Seiten", "Schaltpläne", "mit Lösung"],
         "Elko in der Schaltung verstehen", O+"elko_c_einblick.jpg", dy=70)
nutzen(S+"transistor.pdf", "TECHNIK · ELEKTROTECHNIK", "Transistor\nmit Sensor", "schalten", (3, (20, 60, 575, 330)),
       ["LDR und NTC als Sensor", "Dunkelschaltung erklärt", "Kaltschaltung selbst erklären", "Mit Lösung"],
       "Sensorschaltungen verstehen", O+"transistor_sensor_b_nutzen.jpg")
mockup(S+"schalter.pdf", [1, 3], "TECHNIK · ELEKTROTECHNIK", "Schalter\nund Taster", "Öffner und Schließer",
       ["3 Seiten", "5 Aufgaben", "mit Lösung"], "Schaltzeichen sicher lesen", O+"schalter_taster_a_mockup.jpg")
aufgabe(S+"mond.pdf", "PHYSIK · ASTRONOMIE", "Neumond oder\nVollmond?", (1, (262, 612, 580, 826)),
        "Mondphasen benennen", ["2 Seiten", "Lückentext", "mit Lösung"], "Mondphasen sicher erklären", O+"mondphasen_d_aufgabe.jpg")
vergleich(S+"farbmischung.pdf", (2, 3), "PHYSIK · OPTIK", "RGB-Farben", "Lichtfarben mischen: Aufgabe und Lösung",
          ["3 Seiten", "6 Fragen", "mit Lösung"], "Rot, Grün, Blau verstehen", O+"rgb_farben_e_vergleich.jpg",
          clips=(None, None))
checkliste(S+"ascii.pdf", 1, "INFORMATIK · CODIERUNG", "Binärcode", "Text in Zahlen umwandeln",
           ["Buchstabe zu\nZahl", "Dezimal und\nbinär", "Zahlen zurück\nin Text", "Satz in\nBinärcode", "Mit Lösung"],
           "Wie Computer Text speichern", O+"binaercode_f_checkliste.jpg")
aufgabe(S+"ohm.pdf", "TECHNIK · ELEKTROTECHNIK", "U, R oder I\nberechnen?", (2, (20, 35, 575, 430)),
        "Formeldreieck URI", ["4 Seiten", "5 Aufgaben", "mit Lösung"], "Elektrotechnik sicher rechnen", O+"formeldreieck_d_aufgabe.jpg")
vergleich(S+"prozentwert.pdf", (1, 3), "MATHE · PROZENTRECHNUNG", "Prozentstreifen", "Prozentwert berechnen: Aufgabe und Lösung",
          ["4 Seiten", "3 Aufgabenblöcke", "mit Lösung"], "Prozentwert mit Streifen", O+"prozentstreifen_e_vergleich.jpg",
          clips=(None, None))
