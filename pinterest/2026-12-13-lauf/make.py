import sys; sys.path.insert(0, "../../tools")
import pin_lib
from pin_lib import mockup, nutzen, einblick
_fit = pin_lib.fit
def _klein(d, text, path, max_w, start, min_size=40):
    return _fit(d, text, path, max_w, 92 if ("\n" in text and start >= 110) else start, min_size)
pin_lib.fit = _klein
S = "src/"

mockup(S+"anreissen.pdf", [1, 2], "TECHNIK · METALL", "Anreißen\nund Körnen",
       "Werkzeuge und Arbeitsschritte", ["2 Seiten", "Lesetext", "mit Lösung"],
       "Sauber bohren vorbereiten", "out/anreissen_a_mockup.jpg")
mockup(S+"binom2.pdf", [1, 2], "MATHE · TERME", "Zweite\nbinomische Formel",
       "Lücken füllen und anwenden", ["2 Seiten", "3 Aufgaben", "mit Lösung"],
       "Schrittweise zur Formel", "out/binom2_a_mockup.jpg")
einblick(None, [(S+"linsenkamera.pdf", 1), (S+"brennpunkt.pdf", 2), (S+"bild1.pdf", 1)],
         ["Linsenkamera", "Brennpunkt", "Bild"], "PHYSIK · OPTIK", "Sammellinse",
         "Materialpaket zu Linsen", ["4 Materialien", "Strahlengang", "mit Lösungen"],
         "Linsen verstehen", "out/sammellinse_paket_c_einblick.jpg", dy=70)
mockup(S+"medien.pdf", [1, 2], "MEDIENBILDUNG · INFORMATIK", "Digitale\nMedien",
       "Medium oder App? Nutzung im Alltag", ["2 Seiten", "Lesetext", "mit Lösung"],
       "Medien bewusst nutzen", "out/medien_a_mockup.jpg")
einblick(S+"bohren.pdf", [1, 2, 3], ["Text", "Aufgaben", "Lösung"], "TECHNIK · METALL", "Bohren und\nSenken",
         "Richtiger Bohrer, sicher arbeiten", ["3 Seiten", "5 Aufgaben", "mit Lösung"],
         "Sicher an der Bohrmaschine", "out/bohren_c_einblick.jpg", dy=70)
mockup(None, [(S+"zu_beide.pdf", 1), (S+"zu_wert.pdf", 3), (S+"zu_anti.pdf", 1)], "MATHE · MATERIALPAKET", "Zuordnungen\nund Prozent",
       "Proportional, antiproportional, Prozentwert", ["11 Materialien", "gestuft", "mit Lösungen"],
       "Eine Einheit, viel Übung", "out/zuordnungen_paket_a_mockup.jpg")
nutzen(S+"schatten.pdf", "PHYSIK · OPTIK", "Kern- und\nHalbschatten", "verstehen", (1, (20, 525, 575, 835)),
       ["Wie entsteht ein Schatten?", "Zwei Lichtquellen vergleichen", "Schatten konstruieren", "Mit Lösung"],
       "Optik anschaulich", "out/schatten_b_nutzen.jpg")
nutzen(S+"feilen.pdf", "TECHNIK · METALL", "Feilen in\nMetall", "richtig wählen", (2, (20, 30, 575, 400)),
       ["Metallfeile oder Raspel?", "Fachbegriff-Rätsel", "Welche Feile passt?", "Mit Lösung"],
       "Metall bearbeiten", "out/feilen_b_nutzen.jpg")
nutzen(S+"c_binaer.pdf", "INFORMATIK · MATERIALPAKET", "Codes und\nCodierung", "entschlüsseln", (1, (20, 20, 575, 390)),
       ["Codes im Alltag", "Binärzahlen umrechnen", "Texte in ASCII übersetzen", "4 Materialien mit Lösungen"],
       "Codierung Schritt für Schritt", "out/codes_paket_b_nutzen.jpg")
einblick(None, [(S+"faktor2.pdf", 1), (S+"faktor2.pdf", 2), (S+"faktor2_loes.pdf", 1)], ["Merkkasten", "Übung", "Lösung"],
         "MATHE · KLASSE 7 UND 8", "Faktorisieren", "Binomische Formeln rückwärts", ["3 Seiten", "18 Terme", "mit Lösung"],
         "Vom Term zur Klammer", "out/faktorisieren_c_einblick.jpg", dy=70)
