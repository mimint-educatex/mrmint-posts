import sys; sys.path.insert(0, "../../tools")
import pin_lib
from pin_lib import aufgabe, vergleich, checkliste
_fit = pin_lib.fit
def _klein(d, text, path, max_w, start, min_size=40):
    return _fit(d, text, path, max_w, 92 if ("\n" in text and start >= 110) else start, min_size)
pin_lib.fit = _klein
S = "src/"
O = "out/"
vergleich(S+"werkzeuge.pdf", (2, 3), "TECHNIK · METALL", "Metall-\nwerkzeuge", "Welches Werkzeug wofür? Aufgabe und Lösung",
          ["3 Seiten", "3 Aufgaben", "mit Lösung"], "Werkzeuge sicher zuordnen", O+"metallwerkzeuge_e_vergleich.jpg",
          clips=((20, 50, 575, 560), (20, 50, 575, 430)))
aufgabe(S+"bohren.pdf", "TECHNIK · METALL", "Metallbohrer", (2, (30, 55, 575, 430)),
        "Welcher Bohrer passt?", ["3 Seiten", "4 Aufgaben", "mit Lösung"], "Bohren und Senken in Metall", O+"metallbohrer_d_aufgabe.jpg")
checkliste(S+"stromkreis.pdf", 1, "TECHNIK · ELEKTROTECHNIK", "Kurzschluss", "Was passiert ohne Verbraucher?",
           ["Bauteile des\nStromkreises", "Aktor und\nQuelle erklären", "Kurzschluss\nerklären", "Schaltpläne\nvergleichen", "Mit Lösung"],
           "Gefahr Kurzschluss verstehen", O+"kurzschluss_f_checkliste.jpg")
aufgabe(S+"finsternis.pdf", "PHYSIK · OPTIK", "Mond-\nfinsternis", (1, (25, 418, 575, 830)),
        "Sonne oder Mond?", ["2 Seiten", "3 Aufgaben", "mit Lösung"], "Kern- und Halbschatten erklären", O+"mondfinsternis_d_aufgabe.jpg")
vergleich(S+"codierung.pdf", (2, 4), "INFORMATIK · CODIERUNG", "Eiercode", "Woher kommt das Ei? Aufgabe und Lösung",
          ["Eiercode", "Morsecode", "mit Lösung"], "Codes im Alltag entschlüsseln", O+"eiercode_e_vergleich.jpg",
          clips=((20, 35, 575, 480), (20, 35, 575, 480)))
checkliste(S+"anreissen.pdf", 1, "TECHNIK · METALL", "Reißnadel\nund Körner", "Genau anreißen vor dem Bohren",
           ["Werkzeuge\nerkennen", "Arbeitsschritte\nordnen", "Körnerpunkt\nsetzen", "3 Denkfragen\nlösen", "Mit Lösung"],
           "Anreißen und Körnen üben", O+"reissnadel_f_checkliste.jpg")
aufgabe(S+"feilen.pdf", "TECHNIK · METALL", "Metallfeile", (2, (30, 60, 575, 535)),
        "Feile oder Raspel?", ["3 Seiten", "4 Aufgaben", "mit Lösung"], "Richtig feilen lernen", O+"metallfeile_d_aufgabe.jpg")
vergleich(S+"energiespar.pdf", (1, 3), "TECHNIK · ENERGIETECHNIK", "Passivhaus", "Energiesparhäuser: Aufgabe und Lösung",
          ["3 Seiten", "6 Fragen", "mit Lösung"], "Energiesparhäuser verstehen", O+"passivhaus_e_vergleich.jpg",
          clips=((20, 50, 575, 830), (20, 40, 575, 530)))
vergleich(S+"sammellinse.pdf", (1, 3), "PHYSIK · OPTIK", "Besondere\nLichtstrahlen", "Sammellinse: Aufgabe und Lösung",
          ["4 Seiten", "4 Aufgaben", "mit Lösung"], "Bilder mit Strahlen konstruieren", O+"lichtstrahlen_sammellinse_e_vergleich.jpg",
          clips=((20, 30, 575, 830), (20, 30, 575, 830)))
aufgabe(S+"speicher.pdf", "INFORMATIK · DATEN", "SSD und HDD", (2, (20, 55, 575, 810)),
        "Welches Speichermedium?", ["3 Seiten", "5 Medien", "mit Lösung"], "Speichermedien vergleichen", O+"ssd_hdd_d_aufgabe.jpg")
