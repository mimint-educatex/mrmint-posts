import sys, glob; sys.path.insert(0, "../../tools")
from pin_lib import mockup, nutzen, einblick
S = "src/"
def g(p): return glob.glob(S + p)[0]
BS, BT, BA = S + "bohr/sicher.pdf", S + "bohr/teile.pdf", S + "bohr/schritte.pdf"
DE = g("dreit/x/*_2261254/*Einfuehrung_mit_Loesung*.pdf"); DU = g("dreit/x/*_2261257/*Uebung_mit_Loesung*.pdf")
BI = g("binom/x/*_1711439/Dritte*.pdf"); TE = g("terme/x/*_2010680/Eduki*.pdf"); LF = g("linf/x/*_1971824/Eduki*.pdf")

mockup(None, [(BS, 1), (BT, 1), (BA, 1)], "TECHNIK · STANDBOHRMASCHINE", "Materialpaket\nBohrmaschine",
       "Führerschein: Theorie und Urkunde", ["4 Materialien", "mit Lösungen", "Urkunde"],
       "Sicher an die Bohrmaschine", "out/bohr_paket_a_mockup.jpg")
einblick(None, [(DE, 1), (DU, 1), (DU, 3)], ["Erklärung", "Übung", "Lösung"], "TECHNIK · KLASSE 7 BIS 9", "Dreitafel-\nprojektion",
         "Materialpaket zum Lernen und Üben", ["2 Materialien", "9 Seiten", "mit Lösungen"],
         "Drei Ansichten sicher zeichnen", "out/dreitafel_paket_c_einblick.jpg", dy=70)
einblick(None, [(S + "licht/licht.pdf", 1), (S + "linsk/linsk.pdf", 1), (S + "bel/bel.pdf", 1)], ["Quellen", "Linsen", "Streuung"],
         "PHYSIK · OPTIK", "Materialpaket\nOptik", "Die komplette Einheit zum Licht",
         ["20 Materialien", "Physik", "mit Lösungen"], "Optik von Licht bis Linse", "out/optik_paket_c_einblick.jpg", dy=70)
nutzen(BI, "MATHE · TERME", "Dritte\nbinomische", "Formel üben", (1, (25, 85, 570, 380)),
       ["Merkkasten mit Beispiel", "Lücken füllen", "Hilfen werden weniger", "Lösung auf Seite 2"],
       "2 Seiten mit Lösung", "out/binom3_b_nutzen.jpg")
mockup(TE, [1, 3, 2], "MATHE · KLASSE 7 BIS 9", "Terme\naddieren",
       "und subtrahieren, differenziert", ["4 Stufen", "Experten", "mit Lösungen"],
       "Gleichartige Terme ordnen", "out/terme_addieren_a_mockup.jpg")
einblick(LF, [2, 3, 6], ["Punkte", "Geraden", "Lösung"], "MATHE · FUNKTIONEN", "Lineare\nFunktionen",
         "Wiederholen mit Übungen, Teil II", ["7 Seiten", "5 Aufgaben", "mit Lösungen"],
         "Geradengleichung bestimmen", "out/linfkt2_c_einblick.jpg", dy=70)
nutzen(S + "farb/farb.pdf", "TECHNIK · ELEKTRONIK", "Farbcode\nWiderstand", "Ringe lesen", (1, (30, 440, 565, 700)),
       ["Farbcode-Tabelle", "Werte berechnen", "Farbringe eintragen", "Lösungsblatt dabei"],
       "5 Seiten mit Lösung", "out/farbcode_b_nutzen.jpg")
nutzen(S + "licht/licht.pdf", "PHYSIK · OPTIK", "Lichtquellen", "und Empfänger", (1, (25, 40, 570, 322)),
       ["Infotext lesen", "3 Fragen beantworten", "Begriffe sortieren", "Lösung auf Seite 2"],
       "2 Seiten mit Lösung", "out/lichtquellen_b_nutzen.jpg")
nutzen(S + "sp1/sp1.pdf", "INFORMATIK · DATEN", "Daten\nspeichern", "Wo und wie?", (1, (25, 40, 570, 330)),
       ["USB-Stick, Server, Cloud", "Infotext mit 5 Aufgaben", "Vor- und Nachteile", "Lösung auf Seite 2"],
       "2 Seiten mit Lösung", "out/speichern_b_nutzen.jpg")
mockup(S + "netz/netz.pdf", [1, 2, 3], "INFORMATIK · NETZWERKE", "Lokale\nNetzwerke",
       "Peer-to-Peer und Client-Server", ["3 Seiten", "mit Lösung", "Skizze"],
       "Netzwerkarten vergleichen", "out/lan_a_mockup.jpg")
