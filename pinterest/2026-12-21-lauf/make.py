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
mockup(S+"strom.pdf", [1, 2], "TECHNIK · ENERGIETECHNIK", "Stromversorgung\nim Haus", "Vom Hausanschluss zur Steckdose",
       ["2 Seiten", "8 Aufgaben", "mit Lösung"], "Strom im Haus verstehen", O+"stromversorgung_a_mockup.jpg")
einblick(S+"darlington.pdf", [1, 2, 3], ["Darlington", "Kippstufe", "Lösung"], "TECHNIK · ELEKTROTECHNIK", "Darlington\nSchaltung",
         "Transistoren hintereinander", ["3 Seiten", "Schaltpläne", "mit Lösung"],
         "Kippstufe verstehen", O+"darlington_c_einblick.jpg", dy=70)
nutzen(S+"wasiststrom.pdf", "TECHNIK · ELEKTROTECHNIK", "Elektrischer\nStrom", "verstehen", (1, (20, 85, 575, 290)),
       ["Elektronen und Leiter", "Stromrichtung klären", "Leiter und Isolator sortieren", "Mit Lösung"],
       "Grundlagen der Elektrotechnik", O+"elektrischer_strom_b_nutzen.jpg")
mockup(S+"einheiten.pdf", [1, 2], "TECHNIK · ELEKTROTECHNIK", "Einheiten\numrechnen", "Volt, Ampere, Ohm, kilo, Mega, milli",
       ["3 Seiten", "Umrechnen", "mit Lösung"], "Vorsilben sicher anwenden", O+"einheiten_umrechnen_a_mockup.jpg")
nutzen(S+"widerstaende.pdf", "TECHNIK · ELEKTROTECHNIK", "Veränderbare\nWiderstände", "Poti, LDR, NTC", (1, (20, 465, 575, 650)),
       ["Schaltzeichen zuordnen", "Poti, LDR, NTC, PTC", "Wahr oder falsch", "Mit Lösung"],
       "Sensoren sicher unterscheiden", O+"veraenderbare_widerstaende_b_nutzen.jpg")
# Wiederholungs-Pins
aufgabe(S+"sammellinse.pdf", "PHYSIK · OPTIK", "Bild\nkonstruieren?", (1, (15, 100, 580, 525)),
        "Strahlengang zeichnen", ["2 Seiten", "3 Konstruktionen", "mit Lösung"], "Sammellinse sicher konstruieren", O+"bildkonstruktion_d_aufgabe.jpg")
aufgabe(S+"prozentsatz.pdf", "MATHE · PROZENTRECHNUNG", "Dreisatz oder\nFormel?", (1, (20, 115, 575, 370)),
        "Prozentsatz berechnen", ["4 Seiten", "5 Aufgaben", "mit Lösung"], "Prozentstreifen beschriften", O+"dreisatz_formel_d_aufgabe.jpg")
vergleich(S+"caesar.pdf", (1, 2), "INFORMATIK · VERSCHLÜSSELUNG", "Geheimtext", "Entschlüsseln: Aufgabe und Lösung",
          ["2 Seiten", "3 Aufgaben", "mit Lösung"], "Caesar-Code knacken", O+"geheimtext_e_vergleich.jpg", clips=(None, None))
vergleich(S+"vorwiderstand.pdf", (3, 4), "TECHNIK · ELEKTROTECHNIK", "LEDs in Reihe", "Vorwiderstand berechnen: Aufgabe und Lösung",
          ["4 Seiten", "Rechenschritte", "mit Lösung"], "Mehrere LEDs richtig schalten", O+"leds_in_reihe_e_vergleich.jpg", clips=(None, None))
checkliste(S+"sehschwaeche.pdf", 1, "PHYSIK · OPTIK", "Sehschwächen", "Kurz- und Weitsichtigkeit",
           ["Bildentstehung\nim Auge", "Kurzsichtig\nerklären", "Weitsichtig\nerklären", "Brille: konkav\noder konvex", "Mit Lösung"],
           "Wie Brillen Sehfehler ausgleichen", O+"sehschwaechen_f_checkliste.jpg")
