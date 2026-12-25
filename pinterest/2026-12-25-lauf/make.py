import sys; sys.path.insert(0, "../../tools")
import pin_lib
from pin_lib import mockup, nutzen, einblick, aufgabe, vergleich, checkliste
_fit = pin_lib.fit
def _klein(d, text, path, max_w, start, min_size=40):
    return _fit(d, text, path, max_w, 92 if ("\n" in text and start >= 110) else start, min_size)
pin_lib.fit = _klein
S = "src/"
O = "out/"
# neue Materialien
mockup(S+"bohrfuehrerschein.pdf", [1, 2], "TECHNIK · BOHRMASCHINE", "Bohrmaschinen-\nführerschein", "Bauteile der Standbohrmaschine benennen",
       ["2 Seiten", "9 Begriffe", "mit Lösung"], "Bauteile sicher benennen", O+"bohrfuehrerschein_a_mockup.jpg")
einblick(S+"versorgung.pdf", [1, 2, 3], ["Text und Fragen", "Tabelle", "Lösung"], "TECHNIK · HAUSTECHNIK", "Versorgung und\nEntsorgung",
         "Was kommt ins Haus, was geht hinaus?", ["3 Seiten", "6 Fragen", "mit Lösung"], "Das Haus als System verstehen", O+"versorgung_c_einblick.jpg")
# Wiederholungs-Pins
aufgabe(S+"sehen.pdf", "PHYSIK · SEHEN UND GEHIRN", "Optische\nTäuschung", (2, (20, 30, 575, 520)),
        "Wort oder Farbe?", ["3 Seiten", "5 Fragen", "mit Lösung"], "Warum uns das Gehirn täuscht", O+"taeuschung_d_aufgabe.jpg")
aufgabe(S+"transistor.pdf", "TECHNIK · ELEKTROTECHNIK", "Schwellen-\nspannung", (3, (20, 35, 575, 375)),
        "Schaltet der Transistor?", ["4 Seiten", "7 Aufgaben", "mit Lösung"], "Basisspannung und Transistor", O+"schwellenspannung_d_aufgabe.jpg")
aufgabe(S+"otto.pdf", "TECHNIK · MOBILITÄT", "Viertakt-\nmotor", (2, (20, 255, 575, 530)),
        "Vier Takte erklären", ["4 Seiten", "6 Fragen", "mit Lösung"], "Takte im Motor verstehen", O+"viertaktmotor_d_aufgabe.jpg")
aufgabe(S+"waermedaemmung.pdf", "TECHNIK · ENERGIETECHNIK", "U-Wert", (2, (20, 40, 575, 385)),
        "Wo geht Wärme verloren?", ["3 Seiten", "6 Fragen", "mit Lösung"], "Dämmung verstehen", O+"uwert_d_aufgabe.jpg")
vergleich(S+"linsenkamera.pdf", (1, 2), "PHYSIK · OPTIK", "Bildpunkt", "Fragen zur Sammellinse: Aufgabe und Lösung",
          ["2 Seiten", "4 Fragen", "mit Lösung"], "Wie die Linse Licht bündelt", O+"bildpunkt_e_vergleich.jpg", clips=(None, None))
vergleich(S+"schaltzeichen.pdf", (1, 4), "TECHNIK · ELEKTROTECHNIK", "Elektrobauteile", "Schaltzeichen zuordnen: Aufgabe und Lösung",
          ["5 Seiten", "Bauteil-Tabelle", "mit Lösung"], "Bauteile und ihre Funktion", O+"elektrobauteile_e_vergleich.jpg", clips=((20, 345, 575, 810), (20, 30, 575, 480)))
vergleich(S+"trugbilder.pdf", (1, 3), "PHYSIK · OPTIK", "Optische\nHebung", "Münzexperiment: Aufgabe und Lösung",
          ["3 Seiten", "6 Fragen", "mit Lösung"], "Warum die Münze höher liegt", O+"optische_hebung_e_vergleich.jpg", clips=(None, None))
checkliste(S+"smartgrid.pdf", 1, "TECHNIK · STROMNETZ", "Pumpspeicher-\nkraftwerk", "Smart Grid und Speicher",
           ["Speicher im\nStromnetz", "Smart Meter\nerklären", "Schwankungen\nausgleichen", "Vorteile\nnennen", "Mit Lösung"],
           "Stromnetz und Speicher", O+"pumpspeicher_f_checkliste.jpg")
