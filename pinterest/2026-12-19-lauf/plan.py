import json,re
B={"tech_e":("1028087489876593710","Technik eigen","eigen"),
"nw":("540150617747231926","Naturwissenschaften eduki","eduki"),
"phys_e":("1028087489876593709","Physik eigen","eigen"),
"info_e":("1028087489876593711","Informatik eigen","eigen"),
"mathe_e":("1028087489876593708","Mathematik eigen","eigen")}
S="Sekundarstufe I"
P=[
("endkontrolle_a_mockup","2489121","2026-12-20","07:51","tech_e","Technik","A",1,
 "Endkontrolle Metall: Arbeitsblatt Technik Oberflächenbearbeitung mit Lösung",
 "Endkontrolle Metall: Arbeitsblatt Technik zur Oberflächenbearbeitung, mit Lösung. Die Schülerinnen und Schüler messen ihr Werkstück mit dem Messschieber nach, füllen ein Prüfprotokoll mit Soll und Ist aus und ordnen die Arbeitsschritte vom Entgraten über Schlichtfeile und Kreide bis zur Stahlwolle. Dazu gibt es einen Lückentext und eine Fehleranalyse. Drei Seiten für die Metallbearbeitung an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Endkontrolle und Oberflächenbearbeitung bei Metall für Technik mit Prüfprotokoll und Lösung"),
("mondphasen_d_aufgabe","1755597","2026-12-20","10:53","phys_e","Physik","D",2,
 "Neumond und Vollmond: Arbeitsblatt Physik Mondphasen mit Lösung",
 "Neumond und Vollmond: Arbeitsblatt Physik zu den Mondphasen, mit Lösung. Die Schülerinnen und Schüler lesen einen Infotext, beantworten drei Fragen und füllen einen Lückentext zu Neumond, zunehmender und abnehmender Sichel, Halbmond und Vollmond aus, mit dem Bild der Phasen als Hilfe. So klären sie, warum wir den Mond sehen und wie lange ein Umlauf dauert. Zwei Seiten für Einführung, Übung oder Vertretung in der Sekundarstufe I.",
 "Arbeitsblatt Neumond und Vollmond zu den Mondphasen für Physik mit Lückentext und Lösung"),
("gepolte_bauteile_b_nutzen","2105063","2026-12-20","13:42","nw","Technik","B",1,
 "Gepolte und ungepolte Bauteile: Arbeitsblatt Technik Elektrotechnik mit Lösung",
 "Gepolte und ungepolte Bauteile: Arbeitsblatt Technik Elektrotechnik mit Lösung. Die Schülerinnen und Schüler sortieren Batterie, LED, Kondensator, Festwiderstand und Transistor, bestimmen die Kathode von drei LEDs und wenden die Schwellenspannung an einer Farbtabelle an. Eine Transferaufgabe fragt, warum eine eingebaute LED nicht leuchtet. Fünf Seiten mit Lösungsteil für Einführung oder Übung an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Gepolte und ungepolte Bauteile für Technik Elektrotechnik mit LED, Schwellenspannung und Lösung"),
("binaercode_f_checkliste","1772243","2026-12-20","16:29","info_e","Informatik","F",2,
 "Binärcode und ASCII: Arbeitsblatt Informatik Text in Zahlen umwandeln mit Lösung",
 "Binärcode und ASCII: Arbeitsblatt Informatik Text in Zahlen umwandeln, mit Lösung. Die Schülerinnen und Schüler lesen einen Infotext, klären den Unterschied zwischen Dezimalzahl und Binärzahl, übersetzen ASCII-Zahlenfolgen zurück in Wörter und wandeln einen Satz in Dezimalzahlen und Binärcode um. Eine Tabelle mit Groß- und Kleinbuchstaben hilft dabei. Vier Seiten für Einführung oder Übung an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Binärcode und ASCII für Informatik, Text in Zahlen umwandeln, mit Lösung"),
("transistor_sensor_b_nutzen","2433420","2026-12-20","19:53","nw","Technik","B",1,
 "Transistorschaltung mit Sensor: Arbeitsblatt Technik Dunkelschaltung mit Lösung",
 "Transistorschaltung mit Sensor: Arbeitsblatt Technik zur Dunkelschaltung mit LDR und zur Kaltschaltung mit NTC, mit Lösung. Die Schülerinnen und Schüler füllen einen Lückentext zum Steuerstromkreis aus, ordnen die Wirkungskette, stellen das Poti ein und erklären mit dem Spickzettel, warum die LED bei Dunkelheit oder Kälte angeht. Fünf Seiten mit Lösungsteil für die Elektrotechnik an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Transistorschaltung mit Sensor für Technik mit Dunkelschaltung, LDR, NTC und Lösung"),
("rgb_farben_e_vergleich","2082199","2026-12-21","07:18","nw","Physik","E",2,
 "RGB-Farben: Arbeitsblatt Physik Optik additive Farbmischung mit Lösung",
 "RGB-Farben: Arbeitsblatt Physik Optik zur additiven Farbmischung, mit Lösung. Die Schülerinnen und Schüler lesen, wie Bildschirme aus Rot, Grün und Blau jede Farbe mischen, tragen Mischfarben in eine Tabelle ein, erklären Pixel und Grundfarben und vergleichen mit dem Mischen von Wasserfarben. Dazu gibt es einen Lückentext. Drei Seiten mit sechs Fragen für Übung oder Vertretung an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt RGB-Farben und additive Farbmischung für Physik Optik mit Tabelle und Lösung"),
("elko_c_einblick","2433755","2026-12-21","10:37","tech_e","Technik","C",1,
 "Elko Ein- und Ausschaltverzögerung: Arbeitsblatt Technik Elektrotechnik mit Lösung",
 "Elko Ein- und Ausschaltverzögerung: Arbeitsblatt Technik Elektrotechnik mit Lösung. Am Wassertank-Modell und an Schaltplänen mit Transistor, Taster und Poti erarbeiten die Schülerinnen und Schüler, warum die LED nach dem Loslassen weiterleuchtet. Sie kreuzen richtig oder falsch an, ordnen Abläufe und vergleichen beide Schaltungen. Fünf Seiten plus Lösungsseiten für die Unterrichtsreihe Elektrotechnik an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Elko Ein- und Ausschaltverzögerung für Technik Elektrotechnik mit Schaltplänen und Lösung"),
("prozentstreifen_e_vergleich","1716808","2026-12-21","13:21","mathe_e","Mathe","E",2,
 "Prozentstreifen: Arbeitsblatt Mathe Prozentwert berechnen mit Lösung",
 "Prozentstreifen: Arbeitsblatt Mathe zum Prozentwert, mit Lösung. Die Schülerinnen und Schüler beschriften Prozentstreifen, berechnen den Prozentwert mit einer Tabelle über den Dreisatz und lösen Sachaufgaben zu Rabatt, Schulklasse, Eintrittskarten und Vereinsmitgliedern. Zwei Aufgabenseiten und zwei Lösungsseiten, ideal zur Übung oder Wiederholung an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Prozentstreifen zum Prozentwert für Mathe mit Dreisatz-Tabelle und Lösung"),
("schalter_taster_a_mockup","2105107","2026-12-21","16:46","nw","Technik","A",1,
 "Schalter und Taster: Arbeitsblatt Technik Öffner und Schließer mit Lösung",
 "Schalter und Taster: Arbeitsblatt Technik Elektrotechnik zu Öffner und Schließer, mit Lösung. Die Schülerinnen und Schüler ordnen Schaltzeichen den Bezeichnungen zu, unterscheiden Taster und Stellschalter an Alltagsbeispielen und lesen zwei Schaltbilder mit LED. Eine Fehlersuche zur Türklingel schließt das Blatt ab. Drei Seiten mit fünf Aufgaben, geeignet als Einführung oder Übung an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Schalter und Taster, Öffner und Schließer, für Technik Elektrotechnik mit Lösung"),
("formeldreieck_d_aufgabe","2105079","2026-12-21","20:04","nw","Technik","D",2,
 "Formeldreieck URI: Arbeitsblatt Technik Elektrotechnik Widerstand berechnen mit Lösung",
 "Formeldreieck URI: Arbeitsblatt Technik Elektrotechnik zum Ohmschen Gesetz, mit Lösung. Die Schülerinnen und Schüler berechnen Spannung, Widerstand und Stromstärke, rechnen mA und kΩ um und bestimmen in einer Transferaufgabe den Vorwiderstand einer LED. Das Formeldreieck hilft beim Umstellen der Formel. Vier Seiten mit fünf Aufgaben und Lösungsblatt, einsetzbar zur Übung oder Wiederholung an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Formeldreieck URI zum Ohmschen Gesetz für Technik Elektrotechnik mit Lösung"),
]
if __name__=="__main__":
    times=set(open('/tmp/times.txt').read().split())
    seen=set(); ok=True
    for p in P:
        n,i,d,t,b,f,l,pn,ti,de,al=p
        errs=[]
        if len(ti)>100 or "Lösung" not in ti: errs.append("titel")
        if not 300<=len(de)<=450: errs.append(f"desc {len(de)}")
        if "#" in de+ti+al or "—" in de+ti+al or "–" in de+ti+al or al.startswith("Pin:"): errs.append("zeichen")
        if t in times or t in seen or t.endswith((":00",":15",":30",":45")): errs.append("zeit")
        seen.add(t)
        if errs: ok=False
        print(d,t,i,len(ti),len(de),errs)
    for d in ("2026-12-20","2026-12-21"):
        ts=sorted(p[3] for p in P if p[2]==d); m=[int(x[:2])*60+int(x[3:]) for x in ts]
        print(d,ts,[b-a for a,b in zip(m,m[1:])], 'ok' if all(b-a>=120 for a,b in zip(m,m[1:])) and m[0]>=420 and m[-1]<=21*60+15 else 'BAD')
    print("ALLOK",ok)
