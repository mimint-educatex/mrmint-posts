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
einblick(S+"heizsysteme.pdf", [1, 2, 3], ["Text", "Aufgaben", "Lösung"], "TECHNIK · ENERGIETECHNIK", "Heizsysteme\nim Haus",
         "Wärmepumpe, Pellets, Gas, Öl", ["3 Seiten", "6 Fragen", "mit Lösung"], "Heizungen im Vergleich", O+"heizsysteme_c_einblick.jpg")
mockup(S+"energiespar.pdf", [1, 2], "TECHNIK · ENERGIETECHNIK", "Energiespar-\ntipps", "Stand-by, Küche, Licht, Kühlschrank",
       ["3 Seiten", "6 Fragen", "mit Lösung"], "Strom im Alltag sparen", O+"energiespartipps_a_mockup.jpg")
nutzen(S+"warmwasser.pdf", "TECHNIK · ENERGIETECHNIK", "Warmwasser\nim Haus", "Solar oder Wärmepumpe?", (1, (20, 648, 575, 795)),
       ["Solarkollektor erklären", "Wärmepumpe: Kreislauf", "Gemeinsamkeiten finden", "Mit Lösung"],
       "Warmwasser im Vergleich", O+"warmwasser_b_nutzen.jpg")
mockup(S+"bohr.pdf", [1, 2], "TECHNIK · SICHERHEIT", "Standbohr-\nmaschine", "Sicherheitshinweise zuordnen",
       ["2 Seiten", "5 Bilder", "mit Lösung"], "Sicher bohren im Technikunterricht", O+"bohrmaschine_sicherheit_a_mockup.jpg")
einblick(S+"antriebe.pdf", [1, 2, 3], ["Text", "Fragen", "Lösung"], "TECHNIK · MOBILITÄT", "Alternative\nAntriebe",
         "Elektro, Hybrid, Brennstoffzelle", ["3 Seiten", "6 Fragen", "mit Lösung"], "Antriebe der Zukunft verstehen", O+"alternative_antriebe_c_einblick.jpg", dy=70)
nutzen(S+"primaer.pdf", "TECHNIK · ENERGIETECHNIK", "Primärenergie", "bis Nutzenergie", (1, (20, 595, 575, 805)),
       ["Energieformen ordnen", "Fossil oder regenerativ", "Beispiele nennen", "Mit Lösung"],
       "Die Energiekette verstehen", O+"primaerenergie_b_nutzen.jpg")
# Wiederholungs-Pins
aufgabe(S+"farbcode.pdf", "TECHNIK · ELEKTROTECHNIK", "Welcher\nWiderstand?", (2, (20, 365, 575, 665)),
        "Wert berechnen", ["5 Seiten", "5 Aufgaben", "mit Lösung"], "Ringe ablesen und berechnen", O+"widerstandswert_d_aufgabe.jpg")
vergleich(S+"caesar2.pdf", (1, 3), "INFORMATIK · VERSCHLÜSSELUNG", "Codewort", "Dekodieren: Aufgabe und Lösung",
          ["4 Seiten", "6 Geheimtexte", "mit Lösung"], "Geheimtexte mit Codewort", O+"codewort_e_vergleich.jpg", clips=(None, None))
checkliste(S+"licht.pdf", 1, "PHYSIK · OPTIK", "Lichtstrahlen", "Das Strahlenmodell",
           ["Strahlenmodell\nerklären", "Lichtwege im\nNebel", "Sonne mit Lineal\nbestimmen", "Gerade\nAusbreitung", "Mit Lösung"],
           "Wie sich Licht ausbreitet", O+"lichtstrahlen_f_checkliste.jpg")
vergleich(S+"linse.pdf", (2, 3), "PHYSIK · OPTIK", "Brennweite", "Strahlen zeichnen: Aufgabe und Lösung",
          ["3 Seiten", "5 Aufgaben", "mit Lösung"], "Brennpunkt der Sammellinse", O+"brennweite_e_vergleich.jpg", clips=((20, 30, 575, 340), (20, 500, 575, 795)))
