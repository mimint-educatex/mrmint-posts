import sys, glob; sys.path.insert(0, "../../tools")
from pin_lib import mockup, nutzen, einblick
S = "src/"
def g(p): return glob.glob(S + p)[0]
OT = g("mob/x/Otto*/Eduki*.pdf"); AL = g("mob/x/Alternative*/Eduki*.pdf"); DI = g("mob/x/Dies*/Eduki*.pdf")
SU = g("schr/x/*_2229355/*Uebungsblatt_Eduki.pdf"); SA = g("schr/x/*_2229342/*AB_Eduki.pdf"); SL = g("schr/x/*_2229342/*Loesung.pdf")
SUL = g("schr/x/*_2229355/*Uebungsblatt_Loesung.pdf")

mockup(S + "trug/trug.pdf", [1, 2, 3], "PHYSIK · OPTIK", "Trugbilder\nLichtbrechung",
       "Optische Hebung verstehen", ["3 Seiten", "6 Fragen", "mit Lösung"],
       "Warum die Münze höher wirkt", "out/trugbilder_a_mockup.jpg")
nutzen(S + "linse/linse.pdf", "PHYSIK · OPTIK", "Bildentstehung\nSammellinse", "Bild konstruieren", (2, (10, 140, 400, 420)),
       ["3 Konstruktionen zeichnen", "Gegenstandsweite variieren", "Beobachtung formulieren", "Lösung mit Zeichnung"],
       "2 Seiten mit Lösung", "out/bildentstehung_b_nutzen.jpg")
mockup(S + "proz1/proz1.pdf", [1, 5, 20], "MATHE · PROZENT", "Prozentrechnen\nÜbungen",
       "Mit Prozentstreifen und Dreisatz", ["26 Seiten", "Lösungen", "Tipps"],
       "Prozentwert und Prozentsatz", "out/prozentrechnen_a_mockup.jpg")
einblick(S + "proz2/proz2.pdf", [1, 2, 3], ["Aufgaben", "Aufgaben", "Lösung"], "MATHE · PROZENT", "Prozentsatz\nberechnen",
         "Dreisatz und Formel im Vergleich", ["4 Seiten", "5 Aufgaben", "mit Lösung"],
         "Prozentstreifen beschriften", "out/prozentsatz_c_einblick.jpg")
nutzen(S + "proz3/proz3.pdf", "MATHE · PROZENT", "Vermehrter\nGrundwert", "Signalwörter finden", (1, (20, 120, 580, 510)),
       ["7 Sachaufgaben", "Vermehrt oder vermindert", "Eigene Aufgaben erfinden", "Lösung auf Seite 2"],
       "2 Seiten mit Lösung", "out/grundwert_b_nutzen.jpg")
einblick(S + "code/code.pdf", [1, 3, 4], ["Aufgaben", "Lösung", "Merke"], "INFORMATIK", "Codierung\nim Alltag",
         "Wie Informationen verständlich werden", ["4 Seiten", "5 Aufgaben", "mit Lösung"],
         "Daten, Format, Bedeutung", "out/codierung_c_einblick.jpg")
nutzen(S + "inet/inet.pdf", "INFORMATIK · INTERNET", "Verbindungen\nins Internet", "Router, WLAN, Funk", (1, (20, 45, 575, 330)),
       ["Router, WLAN, Mobilfunk erklärt", "Text und 6 Aufgaben", "Expertenaufgabe 5G und LTE", "Lösung auf Seite 2"],
       "2 Seiten mit Lösung", "out/internet_b_nutzen.jpg")
mockup(None, [(OT, 1), (AL, 1), (DI, 1)], "TECHNIK · ANTRIEBE", "Materialpaket\nMobilität",
       "Otto, Diesel und Elektromotor", ["3 Materialien", "mit Lösungen", "10 Seiten"],
       "Antriebe vergleichen", "out/mobilitaet_paket_a_mockup.jpg")
mockup(None, [(SU, 1), (SA, 1), (SA, 2)], "TECHNIK · KLASSE 7 BIS 9", "Materialpaket\nSchrägbild",
       "Kavalierperspektive zeichnen", ["2 Materialien", "15 Aufgaben", "mit Lösungen"],
       "Von der Vorderfläche zum Körper", "out/schraegbild_paket_a_mockup.jpg")
einblick(None, [(SA, 1), (SA, 2), (SL, 1)], ["Erklärung", "Übung", "Lösung"], "TECHNIK · KLASSE 7 BIS 9", "Schrägbild\nzeichnen",
         "Kavalierperspektive Schritt für Schritt", ["3 Seiten", "7 Übungen", "mit Lösung"],
         "Tiefenkanten sicher zeichnen", "out/schraegbild_c_einblick.jpg")
