import sys; sys.path.insert(0, "../../tools")
import pin_lib
from pin_lib import mockup, nutzen, einblick
_fit = pin_lib.fit
def _klein(d, text, path, max_w, start, min_size=40):
    return _fit(d, text, path, max_w, 92 if ("\n" in text and start >= 110) else start, min_size)
pin_lib.fit = _klein
S = "src/"

mockup(S+"zuordnung.pdf", [1, 7], "MATHE · ZUORDNUNGEN", "Proportional\nantiproportional",
       "Tabellen, Schaubilder, Textaufgaben", ["18 Seiten", "mit Tipps", "mit Lösung"],
       "Zuordnungen sicher üben", "out/zuordnungen_a_mockup.jpg")
einblick(S+"ausmult.pdf", [1, 3, 2], ["Aufgaben", "Experten", "Lösung"], "MATHE · KLASSE 7 BIS 9", "Terme\nausmultiplizieren",
         "Faktor mal Klammer, Vorzeichen beachten", ["4 Seiten", "Expertenaufgaben", "mit Lösung"],
         "Klammern sicher auflösen", "out/ausmultiplizieren_c_einblick.jpg", dy=70)
nutzen(S+"linI.pdf", "MATHE · LINEARE FUNKTIONEN", "Lineare\nFunktionen", "wiederholen", (2, (20, 20, 575, 420)),
       ["Funktionsgleichung aufstellen", "Punktprobe und Wertetabelle", "Steigung und y-Achsenabschnitt", "Lösungen ab Seite 5"],
       "Wiederholen mit System", "out/linfkt1_b_nutzen.jpg")
einblick(None, [(S+"linI.pdf", 1), (S+"linII.pdf", 1), (S+"linI.pdf", 5)], ["Teil I", "Teil II", "Lösung"],
         "MATHE · MATERIALPAKET", "Lineare\nFunktionen", "Zwei Wiederholungsblätter im Paket",
         ["2 Materialien", "14 Seiten", "mit Lösungen"], "Funktionen wiederholen", "out/linfkt_paket_c_einblick.jpg", dy=70)
mockup(S+"spiegel.pdf", [1, 2, 3], "PHYSIK · OPTIK", "Spiegelbild",
       "Reflexion und Trugbild verstehen", ["4 Seiten", "Konstruktion", "mit Lösung"],
       "Optik anschaulich", "out/spiegelbild_a_mockup.jpg")
nutzen(S+"farben.pdf", "PHYSIK · OPTIK", "Weißes Licht", "zerlegen", (1, (30, 160, 565, 400)),
       ["Wie wirkt ein Prisma?", "Farbspektrum in Reihenfolge", "6 Fragen zum Text", "Mit Lösung"],
       "Regenbogen erklärt", "out/weisses_licht_b_nutzen.jpg")
nutzen(S+"gewinde.pdf", "TECHNIK · METALL", "Kernloch\nberechnen", "für Gewinde", (3, (20, 30, 575, 400)),
       ["Formel für den Kernloch-Durchmesser", "Nenndurchmesser und Steigung", "Rechenbeispiele M10 und M5", "Mit Lösung"],
       "Gewinde schneiden vorbereiten", "out/gewinde_b_nutzen.jpg")
mockup(None, [(S+"schraeg_ab.pdf", 1), (S+"schraeg_loes.pdf", 1), (S+"schraeg2.pdf", 1)], "TECHNIK · MATERIALPAKET", "Schrägbild\nzeichnen",
       "Kavalierperspektive Schritt für Schritt", ["2 Materialien", "Zeichenübungen", "mit Lösungen"],
       "Räumlich zeichnen lernen", "out/schraegbild_paket_a_mockup.jpg")
einblick(S+"mauer.pdf", [3, 4, 5], ["Fehler finden", "Grundriss", "Lösung"], "TECHNIK · BAUTECHNIK", "Mauerverbände",
         "Läufer und Binder unterscheiden", ["6 Seiten", "Ausschneiden", "mit Lösung"],
         "Mauern verstehen", "out/mauerverbaende_c_einblick.jpg", dy=70)
nutzen(S+"ki.pdf", "INFORMATIK · MEDIENBILDUNG", "KI im\nAlltag", "erkennen", (1, (20, 190, 575, 560)),
       ["KI oder keine KI?", "Lückentext mit Wortbox", "TikTok-Empfehlungen verstehen", "Mit Lösung"],
       "Künstliche Intelligenz verstehen", "out/ki_alltag_b_nutzen.jpg")
