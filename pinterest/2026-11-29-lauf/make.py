import sys, glob; sys.path.insert(0, "../../tools")
from pin_lib import mockup, nutzen, einblick
S = "src/"
def g(p): return glob.glob(S + p)[0]

ZU = (g("z_zuord/*_1709208/Proportionale und anti*.pdf"), g("z_zuord/*_1720901/*.pdf"), g("z_zuord/*_1720910/Eduki*.pdf"))
EL = (g("z_elektro/*_2105040/1 *.pdf"), g("z_elektro/*_2105053/3 *.pdf"), g("z_elektro/*_2105056/4 *.pdf"))
MB = (g("z_microbit/*_2210802/microbit*.pdf"), g("z_microbit/*_2409871/Schaltungsheft_Elektrotechnik_Eduki*.pdf"), g("z_microbit/*_2409866/Uebersicht*.pdf"))
BI = g("z_binomfakt/*/Binomische Formeln faktorisieren (stufendifferenzi.pdf")
BL = g("z_binomfakt/*/1_Binomische*.pdf")
DZ = g("z_daz/*/Mathe_Lernheft_VKL_DaZ_MrMint.pdf")
DL = g("z_daz/*/Mathe_Lernheft_VKL_DaZ_Loesungen_MrMint.pdf")
EM = g("z_email/*/Eduki*.pdf")

mockup(None, [(ZU[0], 1), (ZU[1], 1), (ZU[2], 1)], "MATHE · KLASSE 7", "Materialpaket\nZuordnungen",
       "Proportional und antiproportional üben", ["3 Materialien", "mit Lösungen", "Checkliste"],
       "Zuordnungen sicher können", "out/zuordnungen_paket_a_mockup.jpg")
mockup(None, [(EL[0], 1), (EL[1], 1), (EL[2], 1)], "TECHNIK · ELEKTROTECHNIK", "Materialpaket\nElektrotechnik",
       "Strom, Einheiten, Schaltzeichen, Stromkreis", ["5 Materialien", "mit Lösungen", "Grundlagen"],
       "Der Einstieg in die Elektrotechnik", "out/elektro_grundlagen_paket_a_mockup.jpg")
mockup(None, [(MB[0], 1), (MB[1], 1), (MB[2], 1)], "TECHNIK · KLASSE 10", "Materialpaket\nmicro:bit",
       "Programmieren und Schaltungen bauen", ["3 Materialien", "Lernheft", "mit Lösungen"],
       "Vom Code zur Schaltung", "out/microbit_paket_a_mockup.jpg")
mockup(None, [(BI, 1), (BI, 2), (BL, 1)], "MATHE · KLASSE 8", "Binomische Formeln\nfaktorisieren",
       "Stufendifferenziert, immer weniger Hilfe", ["3 Aufgaben", "mit Lösung", "Lehrermaterial"],
       "Faktorisieren in Stufen", "out/binom_faktorisieren_a_mockup.jpg")
einblick(None, [(DZ, 1), (DZ, 9), (DL, 2)], ["Lernheft", "Übung", "Lösung"], "MATHE · VKL UND DAZ", "Mathe DaZ",
         "Lernheft für VKL und Förderunterricht", ["126 Seiten", "8 Kapitel", "Lösungsheft"],
         "Grundrechnen mit Wortkasten", "out/mathe_daz_c_einblick.jpg")
mockup(S + "lichtausbreitung.pdf", [1, 2, 1], "PHYSIK · OPTIK", "Ausbreitung\ndes Lichts",
       "Strahlenmodell mit Alltagsbezug", ["2 Seiten", "Strahlenmodell", "mit Lösung"],
       "Licht geht geradeaus", "out/lichtausbreitung_a_mockup.jpg")
mockup(S + "brennpunkt.pdf", [1, 2, 3], "PHYSIK · OPTIK", "Sammellinse\nBrennpunkt",
       "Brennpunkt und Brennweite zeichnen", ["3 Seiten", "5 Aufgaben", "mit Lösung"],
       "Licht bündeln verstehen", "out/brennpunkt_a_mockup.jpg")
mockup(S + "diesel.pdf", [1, 2, 3], "TECHNIK · KLASSE 9", "Dieselmotor",
       "Funktion und Vergleich mit dem Ottomotor", ["3 Seiten", "6 Fragen", "mit Lösung"],
       "Selbstzündung einfach erklärt", "out/dieselmotor_a_mockup.jpg")
einblick(S + "caesar2.pdf", [1, 2, 3], ["Dekodieren", "Enkodieren", "Lösung"], "INFORMATIK · KLASSE 7",
         "Caesar-\nVerschlüsselung", "Mit Codewort dekodieren und enkodieren", ["4 Seiten", "2 Aufgaben", "mit Lösung"],
         "Geheimschrift im Unterricht", "out/caesar_codewort_c_einblick.jpg")
nutzen(EM, "MEDIENBILDUNG · IT", "E-Mail\nschreiben", "Mit Regeln geübt.", (2, (22, 436, 560, 650)),
       ["Betreff, Anrede, Grußformel", "5 Fragen zum Text", "Eigene E-Mail verfassen", "Lösung mit Muster-Mail"],
       "2 Seiten mit Lösung", "out/email_b_nutzen.jpg")
