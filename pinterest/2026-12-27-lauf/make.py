import sys; sys.path.insert(0, "../../tools")
import pin_lib
from pin_lib import aufgabe, vergleich, checkliste
_fit = pin_lib.fit
def _klein(d, text, path, max_w, start, min_size=40):
    return _fit(d, text, path, max_w, 92 if ("\n" in text and start >= 110) else start, min_size)
pin_lib.fit = _klein
S = "src/"
O = "out/"
aufgabe(S+"beleuchtet.pdf", "PHYSIK · OPTIK", "Beleuchtete\nObjekte", (1, (20, 494, 575, 825)),
        "Was passiert mit Licht?", ["2 Seiten", "2 Fragen", "mit Lösung"], "Wie wir beleuchtete Dinge sehen", O+"beleuchtete_objekte_d_aufgabe.jpg")
checkliste(S+"lichtquellen.pdf", 1, "PHYSIK · OPTIK", "Natürliche\nLichtquellen", "Quelle oder Empfänger?",
           ["Lichtquellen\nerklären", "Lichtempfänger\nnennen", "Natürlich und\nkünstlich sortieren", "Text lesen,\nFragen lösen", "Mit Lösung"],
           "Lichtquellen sicher unterscheiden", O+"natuerliche_lichtquellen_f_checkliste.jpg")
checkliste(S+"unsichtbar.pdf", 1, "PHYSIK · OPTIK", "Infrarot\nund UV", "Unsichtbares Licht im Alltag",
           ["Infrarotlicht\nerklären", "UV-Licht\nbeschreiben", "Wärmebildkamera\nverstehen", "6 Fragen\nbeantworten", "Mit Lösung"],
           "Unsichtbares Licht verstehen", O+"infrarot_uv_f_checkliste.jpg")
aufgabe(S+"gewinde.pdf", "TECHNIK · METALL", "Innengewinde\nschneiden", (2, (20, 60, 575, 272)),
        "Richtige Reihenfolge?", ["3 Seiten", "5 Aufgaben", "mit Lösung"], "Vom Kernloch zum Gewinde", O+"innengewinde_d_aufgabe.jpg")
vergleich(S+"saegen.pdf", (1, 3), "TECHNIK · METALL", "Sägeblatt", "Grob oder fein: Aufgabe und Lösung",
          ["3 Seiten", "6 Aufgaben", "mit Lösung"], "Das richtige Sägeblatt wählen", O+"saegeblatt_e_vergleich.jpg",
          clips=(None, None))
aufgabe(S+"diesel.pdf", "TECHNIK · MOBILITÄT", "Selbstzündung", (2, (20, 40, 575, 400)),
        "Kannst du das erklären?", ["3 Seiten", "6 Fragen", "mit Lösung"], "Wie der Diesel zündet", O+"selbstzuendung_d_aufgabe.jpg")
vergleich(S+"relais.pdf", (1, 3), "TECHNIK · ELEKTROTECHNIK", "Relais\nAufbau", "Bauteile beschriften: Aufgabe und Lösung",
          ["3 Seiten", "5 Aufgaben", "mit Lösung"], "Aufbau des Relais verstehen", O+"relais_aufbau_e_vergleich.jpg",
          clips=((20, 105, 575, 830), (20, 90, 575, 640)))
aufgabe(S+"fehler.pdf", "TECHNIK · ELEKTROTECHNIK", "Fehlerquellen", (2, (20, 400, 575, 680)),
        "Schaltung defekt?", ["3 Seiten", "Checkliste", "mit Lösung"], "Fehler systematisch finden", O+"fehlerquellen_d_aufgabe.jpg")
vergleich(S+"clientserver.pdf", (1, 2), "INFORMATIK · NETZWERKE", "Anfrage und\nAntwort", "Client und Server: Aufgabe und Lösung",
          ["2 Seiten", "4 Aufgaben", "mit Lösung"], "Client und Server verstehen", O+"anfrage_antwort_e_vergleich.jpg",
          clips=((20, 300, 575, 830), (20, 25, 575, 520)))
vergleich(S+"lasten.pdf", (2, 4), "TECHNIK · BAUTECHNIK", "Zugkraft und\nDruckkraft", "Biegebelastungen: Aufgabe und Lösung",
          ["4 Seiten", "Zeichenaufgabe", "mit Lösung"], "Kräfte am Balken einzeichnen", O+"zugkraft_druckkraft_e_vergleich.jpg")
