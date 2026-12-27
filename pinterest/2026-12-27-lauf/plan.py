import json
B={"nat":"540150617747231926","dig":"540150617747591295","phys":"1028087489876593709","tech":"1028087489876593710","info":"1028087489876593711"}
# (datum, zeit, bild, id, fach, layout, pin_nr, board, titel, text, alt, pruefung, boardname, typ)
P=[
("2026-12-28","07:09","natuerliche_lichtquellen_f_checkliste.jpg","1712558","Physik","F",2,B["phys"],
 "Natürliche Lichtquellen: Arbeitsblatt Physik Optik Lichtquelle und Lichtempfänger mit Lösung",
 "Natürliche Lichtquellen: Arbeitsblatt Physik Optik zu Lichtquelle und Lichtempfänger mit Lösung. Die Schülerinnen und Schüler lesen einen Text, erklären die Begriffe und sortieren Sonne, Stern, Kerze, Lampe, Auge und Solarzelle in eine Tabelle mit natürlichen und künstlichen Lichtquellen und Lichtempfängern. Zwei Seiten mit drei Fragen und Lösung für Einführung oder Übung in der Sekundarstufe I.",
 "Arbeitsblatt Natürliche Lichtquellen für Physik Optik mit Lichtempfänger, Tabelle und Lösung",
 "Ordner _1712558 = Katalog (1,99€), PDF 2 Seiten, 3 Fragen + Tabelle, Lösung S. 2, 2. Pin, Layout F","Physik eigen","eigen"),
("2026-12-28","10:17","selbstzuendung_d_aufgabe.jpg","1995368","Technik","D",2,B["nat"],
 "Selbstzündung: Arbeitsblatt Technik Dieselmotor Funktion und Vergleich mit Ottomotor mit Lösung",
 "Selbstzündung: Arbeitsblatt Technik zum Dieselmotor mit Lösung. Die Schülerinnen und Schüler lesen, wie Verdichtung, Einspritzung und Selbstzündung ablaufen, beschreiben die vier Arbeitsschritte und vergleichen Diesel und Ottomotor, etwa bei Zündkerze, Effizienz und Abgasen. Drei Seiten mit sechs Fragen und Musterlösung für Übung oder Unterrichtsreihe an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Selbstzündung für Technik zum Dieselmotor mit sechs Fragen und Lösung",
 "Ordner _1995368 = Katalog (1,99€), PDF 3 Seiten, 6 Fragen, Musterlösung S. 3, 2. Pin, Layout D","Naturwissenschaften eduki","eduki"),
("2026-12-28","13:03","innengewinde_d_aufgabe.jpg","2433773","Technik","D",2,B["tech"],
 "Innengewinde schneiden: Arbeitsblatt Technik Metall Gewindebohrer Reihenfolge mit Lösung",
 "Innengewinde schneiden: Arbeitsblatt Technik Metallbearbeitung mit Lösung. Die Schülerinnen und Schüler bringen sieben Arbeitsschritte vom Kernloch bis zur Gewindeprobe in die richtige Reihenfolge, unterscheiden Innen- und Außengewinde, ordnen Vorschneider, Mittelschneider und Fertigschneider zu und finden typische Fehler. Drei Seiten mit fünf Aufgaben und Lösung für Einführung oder Übung in der Sekundarstufe I.",
 "Arbeitsblatt Innengewinde schneiden für Technik Metall mit Reihenfolge-Aufgabe und Lösung",
 "Ordner _2433773 = Katalog (2,99€), PDF 3 Seiten, 5 Aufgaben, Lösung S. 3, 2. Pin, Layout D","Technik eigen","eigen"),
("2026-12-28","16:09","anfrage_antwort_e_vergleich.jpg","1860879","Informatik","E",2,B["dig"],
 "Anfrage und Antwort: Arbeitsblatt Informatik Client-Server-Prinzip Netzwerk mit Lösung",
 "Anfrage und Antwort: Arbeitsblatt Informatik zum Client-Server-Prinzip mit Lösung. Die Schülerinnen und Schüler beschreiben, wie Client und Server Daten austauschen, unterscheiden Dateiserver, Druckserver und Webserver und vergleichen das Pull-Modell mit dem Push-Modell am Beispiel Livestream und Streaming. Zwei Seiten mit vier Aufgaben und Lösung für Einführung oder Übung an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Anfrage und Antwort für Informatik zum Client-Server-Prinzip mit Aufgaben und Lösung",
 "Ordner _1860879 = Katalog (1,99€), PDF 2 Seiten, 4 Aufgaben, Lösung S. 2, 2. Pin, Layout E","Digitale Bildung eduki","eduki"),
("2026-12-28","19:14","infrarot_uv_f_checkliste.jpg","2082211","Physik","F",2,B["nat"],
 "Infrarot und UV: Arbeitsblatt Physik Optik Unsichtbares Licht Wärmebildkamera mit Lösung",
 "Infrarot und UV: Arbeitsblatt Physik Optik zum unsichtbaren Licht mit Lösung. Die Schülerinnen und Schüler lesen, wo Infrarotlicht und Ultraviolettlicht im Spektrum liegen, erklären Wärmebildkamera, Bewegungsmelder und Fernbedienung und beschreiben Nutzen und Gefahren von UV-Strahlung. Drei Seiten mit sechs Fragen und Lösungsblatt für Übung oder Unterrichtsreihe in der Sekundarstufe I.",
 "Arbeitsblatt Infrarot und UV für Physik Optik zum unsichtbaren Licht mit Lösung",
 "Ordner _2082211 = Katalog (1,99€), PDF 3 Seiten, 6 Fragen, Lösungsblatt S. 3, 2. Pin, Layout F","Naturwissenschaften eduki","eduki"),
("2026-12-29","07:16","zugkraft_druckkraft_e_vergleich.jpg","1761730","Technik","E",2,B["tech"],
 "Zugkraft und Druckkraft: Arbeitsblatt Technik Bautechnik Biegebelastung mit Lösung",
 "Zugkraft und Druckkraft: Arbeitsblatt Technik Bautechnik zu Lasten und Kräften an Gebäuden mit Lösung. Die Schülerinnen und Schüler zeichnen bei Balken mit verschiedener Auflagerung Zugkraft, Druckkraft und neutrale Zone ein und beantworten acht Fragen zu Eigenlasten, Verkehrslasten, Fundament und tragenden Wänden. Vier Seiten mit Lösung für Übung oder Unterrichtsreihe an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Zugkraft und Druckkraft für Technik Bautechnik mit Zeichenaufgabe und Lösung",
 "Ordner _1761730 = Katalog (2,99€), PDF 4 Seiten, 8 Fragen + Zeichenaufgabe, Lösung S. 3-4, 2. Pin, Layout E","Technik eigen","eigen"),
("2026-12-29","10:26","beleuchtete_objekte_d_aufgabe.jpg","1712567","Physik","D",2,B["nat"],
 "Beleuchtete Objekte: Arbeitsblatt Physik Optik Streuung, Reflexion, Absorption mit Lösung",
 "Beleuchtete Objekte: Arbeitsblatt Physik Optik zu Streuung, Reflexion und Absorption mit Lösung. Die Schülerinnen und Schüler erklären, warum wir Gegenstände nur sehen, wenn Licht auf sie trifft und gestreut wird, beschreiben jeden Fall an einem Beispiel und ordnen Begriffe wie Durchlassen zu Strahlenbildern zu. Zwei Seiten mit zwei Fragen und Lösung für Einführung oder Übung in der Sekundarstufe I.",
 "Arbeitsblatt Beleuchtete Objekte für Physik Optik mit Streuung, Reflexion, Strahlenbildern und Lösung",
 "Ordner _1712567 = Katalog (1,99€), PDF 2 Seiten, 2 Fragen + Zuordnen, Lösung S. 2, 2. Pin, Layout D","Naturwissenschaften eduki","eduki"),
("2026-12-29","12:57","relais_aufbau_e_vergleich.jpg","2105114","Technik","E",2,B["nat"],
 "Relais Aufbau: Arbeitsblatt Technik Elektrotechnik Bauteile beschriften mit Lösung",
 "Relais Aufbau: Arbeitsblatt Technik Elektrotechnik zum elektromagnetischen Schalter mit Lösung. Die Schülerinnen und Schüler beschriften Elektromagnet, Anker, Arbeitskontakte, Steuerstromkreis und Arbeitsstromkreis, erklären den Funktionsablauf in drei Schritten und lösen eine Anwendungsaufgabe mit Türöffner. Drei Seiten mit fünf Aufgaben und Lösung für Einführung oder Übung an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Relais Aufbau für Technik Elektrotechnik mit Bauteilen beschriften und Lösung",
 "Ordner _2105114 = Katalog (1,99€), PDF 3 Seiten, 5 Aufgaben, Lösung S. 3, 2. Pin, Layout E","Naturwissenschaften eduki","eduki"),
("2026-12-29","15:37","saegeblatt_e_vergleich.jpg","2406298","Technik","E",2,B["tech"],
 "Sägeblatt wählen: Arbeitsblatt Technik Metall sägen Handbügelsäge mit Lösung",
 "Sägeblatt wählen: Arbeitsblatt Technik zum Metall sägen mit Lösung. Die Schülerinnen und Schüler erkennen, wie das Sägeblatt der Handbügelsäge richtig eingespannt wird, entscheiden bei Stahlblech, Rundstab und Alublock zwischen grobem und feinem Blatt und ordnen die Arbeitsschritte vom Anreißen bis zum Entgraten. Drei Seiten mit sechs Aufgaben und Lösung für Einführung oder Übung in der Sekundarstufe I.",
 "Arbeitsblatt Sägeblatt wählen für Technik Metall sägen mit grob oder fein und Lösung",
 "Ordner _2406298 = Katalog (2,99€), PDF 3 Seiten, 6 Aufgaben, Lösung S. 3, 2. Pin, Layout E","Technik eigen","eigen"),
("2026-12-29","19:22","fehlerquellen_d_aufgabe.jpg","2105220","Technik","D",2,B["tech"],
 "Fehlerquellen: Arbeitsblatt Technik Elektrotechnik Fehlersuche in Schaltungen mit Lösung",
 "Fehlerquellen: Arbeitsblatt Technik Elektrotechnik zur Fehlersuche in Schaltungen mit Lösung. Die Schülerinnen und Schüler lernen typische Fehler wie falsche Polung, zu kleinen Vorwiderstand und Wackelkontakt kennen, prüfen mit dem Multimeter und arbeiten eine Checkliste zur systematischen Fehlersuche ab. Drei Seiten mit Verständnisfragen, Fehlerdiagnose und Lösung für Übung oder Unterrichtsreihe in der Sekundarstufe I.",
 "Arbeitsblatt Fehlerquellen für Technik Elektrotechnik mit Checkliste zur Fehlersuche und Lösung",
 "Ordner _2105220 = Katalog (1,99€), PDF 3 Seiten, Fragen + Checkliste, Lösung S. 3, 2. Pin, Layout D","Technik eigen","eigen"),
]
if __name__=="__main__":
    used=set(json.load(open('used_times.json')))
    seen=set(); bad=0
    for p in P:
        d,z,bild,mid,fach,lay,n,b,t,x,alt,pr,bn,bt=p
        ok = len(t)<=100 and "Lösung" in t and 300<=len(x)<=450 and "#" not in t+x and "–" not in t+x+alt and "—" not in t+x+alt and not alt.startswith("Pin:") and "Leone" not in t+x+alt
        if z in used or z in seen or z[3:] in("00","15","30","45") or not ("07:00"<=z<="21:15"): ok=False
        seen.add(z); print(d,z,len(t),len(x),ok); bad+= (not ok)
    print("bad",bad)
    for day in ("2026-12-28","2026-12-29"):
        m=[int(p[1][:2])*60+int(p[1][3:]) for p in P if p[0]==day]
        print(day,[m[i+1]-m[i] for i in range(len(m)-1)])
