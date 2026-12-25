import json
B={"nat":"540150617747231926","phys":"1028087489876593709","tech":"1028087489876593710"}
# (datum, zeit, bild, id, fach, layout, pin_nr, board, titel, text, alt, pruefung)
P=[
("2026-12-26","07:47","bohrfuehrerschein_a_mockup.jpg","1832476","Technik","A",1,B["tech"],
 "Bohrmaschinenführerschein: Arbeitsblatt Technik Standbohrmaschine Bestandteile mit Lösung",
 "Bohrmaschinenführerschein: Arbeitsblatt Technik zu den Bestandteilen der Standbohrmaschine mit Lösung. Die Schülerinnen und Schüler ordnen neun Begriffe wie Bohrfutter, Bohrspindel, Maschinentisch, Vorschubhebel und Notaus den richtigen Bauteilen in der Zeichnung zu. Zwei Seiten mit Lösungsblatt, ideal als Einstieg vor dem ersten Bohren in der Werkstatt an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Bohrmaschinenführerschein für Technik mit Zeichnung der Standbohrmaschine und Lösung",
 "Ordner _1832476 = Katalog (1,99€), PDF 2 Seiten, 9 Begriffe, Lösung S. 2"),
("2026-12-26","10:34","taeuschung_d_aufgabe.jpg","1890965","Physik","D",2,B["nat"],
 "Optische Täuschung: Arbeitsblatt Physik Sehen und Gehirn Wahrnehmung mit Lösung",
 "Optische Täuschung: Arbeitsblatt Physik zum Sehen und Gehirn mit Lösung. Die Schülerinnen und Schüler erklären, warum das Bild auf der Netzhaut Kopf steht und wir trotzdem aufrecht sehen, deuten ein Kippbild aus zwei Gesichtern und einem Pokal und lesen Farbwörter, bei denen Wort und Farbe nicht zusammenpassen. Drei Seiten mit fünf Fragen und Lösung für Einführung oder Übung in der Sekundarstufe I.",
 "Arbeitsblatt Optische Täuschung für Physik Sehen und Gehirn mit Kippbild, Farbwörtern und Lösung",
 "Ordner _1890965 = Katalog (1,99€), PDF 3 Seiten, 5 Fragen + Kippbild + Farbwörter, Lösung S. 3, 2. Pin, Layout D"),
("2026-12-26","13:23","schwellenspannung_d_aufgabe.jpg","2105121","Technik","D",2,B["tech"],
 "Schwellenspannung: Arbeitsblatt Technik Transistor und Dunkelschaltung mit Lösung",
 "Schwellenspannung: Arbeitsblatt Technik Elektrotechnik zum Transistor und zur Dunkelschaltung mit Lösung. Die Schülerinnen und Schüler beschriften Kollektor, Basis und Emitter, prüfen bei welcher Basisspannung der Transistor schaltet und erklären die Rolle von LDR, Potentiometer und Vorwiderstand. Vier Seiten mit sieben Aufgaben und Lösungsblatt für Übung oder Unterrichtsreihe an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Schwellenspannung für Technik Elektrotechnik mit Transistor, Dunkelschaltung und Lösung",
 "Ordner _2105121 = Katalog (2,99€), PDF 4 Seiten, 7 Aufgaben, Lösung S. 4, 2. Pin, Layout D"),
("2026-12-26","16:37","versorgung_c_einblick.jpg","1750258","Technik","C",1,B["nat"],
 "Versorgung und Entsorgung: Arbeitsblatt Technik Haustechnik Stoffe, Energie, Signale mit Lösung",
 "Versorgung und Entsorgung: Arbeitsblatt Technik zum Haus als System mit Lösung. Die Schülerinnen und Schüler lesen einen Text über Stoffe, Energie und Signale, die in ein Haus hinein und hinaus gehen, beantworten sechs Fragen und ordnen Geräten wie Toaster, Mixer und Föhn die passende Energieform zu. Drei Seiten mit Musterlösung für Einführung oder Übung in der Sekundarstufe I.",
 "Arbeitsblatt Versorgung und Entsorgung für Technik Haustechnik mit Fragen, Tabelle und Lösung",
 "Ordner _1750258 = Katalog (1,99€), PDF 3 Seiten, 6 Fragen + Tabelle, Lösung S. 3"),
("2026-12-26","19:18","optische_hebung_e_vergleich.jpg","1927490","Physik","E",2,B["phys"],
 "Optische Hebung: Arbeitsblatt Physik Optik Lichtbrechung Münzexperiment mit Lösung",
 "Optische Hebung: Arbeitsblatt Physik Optik zur Lichtbrechung mit Lösung. Die Schülerinnen und Schüler erklären am Münzexperiment, warum eine Münze im Wasser höher zu liegen scheint, beschreiben den Weg des Lichts Schritt für Schritt und nennen das Trugbild als Fachbegriff. Dazu gibt es eine Transferaufgabe zum Angelschüler. Drei Seiten mit sechs Fragen und Lösung für Einführung oder Übung in der Sekundarstufe I.",
 "Arbeitsblatt Optische Hebung für Physik Optik mit Münzexperiment, Lichtbrechung und Lösung",
 "Ordner _1927490 = Katalog (1,99€), PDF 3 Seiten, 6 Fragen, Musterlösung S. 3, 2. Pin, Layout E"),
("2026-12-27","07:23","viertaktmotor_d_aufgabe.jpg","1985023","Technik","D",2,B["nat"],
 "Viertaktmotor: Arbeitsblatt Technik Ottomotor und Zweitaktmotor mit Lösung",
 "Viertaktmotor: Arbeitsblatt Technik Mobilität zu Ottomotor und Zweitaktmotor mit Lösung. Die Schülerinnen und Schüler lesen, wie Ansaugen, Verdichten, Arbeiten und Ausstoßen ablaufen, vergleichen Viertakter und Zweitakter und beschriften Zündkerze, Kolben, Ventile und Kurbelwelle. Vier Seiten mit sechs Fragen und Musterlösung für Übung oder Unterrichtsreihe in der Sekundarstufe I.",
 "Arbeitsblatt Viertaktmotor für Technik Mobilität mit Ottomotor, Zweitaktmotor und Lösung",
 "Ordner _1985023 = Katalog (2,99€), PDF 4 Seiten, 6 Fragen, Musterlösung S. 3, 2. Pin, Layout D"),
("2026-12-27","10:48","bildpunkt_e_vergleich.jpg","1794801","Physik","E",2,B["phys"],
 "Bildpunkt: Arbeitsblatt Physik Optik Sammellinse und Linsenkamera mit Lösung",
 "Bildpunkt: Arbeitsblatt Physik Optik zur Sammellinse und Linsenkamera mit Lösung. Die Schülerinnen und Schüler erklären, warum die Lochkamera Bildflecke erzeugt, wie die Linse Lichtstrahlen bündelt und warum das Bild unscharf wird, wenn der Schirm falsch steht. Dazu gibt es eine Abbildung mit Gegenstandsweite und Bildweite. Zwei Seiten mit vier Fragen und Lösung für Einführung oder Übung in der Sekundarstufe I.",
 "Arbeitsblatt Bildpunkt für Physik Optik zur Sammellinse und Linsenkamera mit Lösung",
 "Ordner _1794801 = Katalog (1,99€), PDF 2 Seiten, 4 Fragen, Lösung S. 2, 2. Pin, Layout E"),
("2026-12-27","13:39","uwert_d_aufgabe.jpg","1985072","Technik","D",2,B["nat"],
 "U-Wert: Arbeitsblatt Technik Wärmedämmung Energietechnik mit Lösung",
 "U-Wert: Arbeitsblatt Technik Energietechnik zur Wärmedämmung mit Lösung. Die Schülerinnen und Schüler erklären, was der U-Wert über ein Bauteil aussagt, unterscheiden Luftaustausch und Wärmeleitung, vergleichen Dämmstoffe mit Lufteinschlüssen und deuten ein Wärmebild der Thermografie. Drei Seiten mit sechs Fragen und Musterlösung für Übung oder Unterrichtsreihe an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt U-Wert für Technik Energietechnik zur Wärmedämmung mit Fragen und Lösung",
 "Ordner _1985072 = Katalog (1,99€), PDF 3 Seiten, 6 Fragen, Musterlösung S. 3, 2. Pin, Layout D"),
("2026-12-27","16:54","pumpspeicher_f_checkliste.jpg","1881032","Technik","F",2,B["tech"],
 "Pumpspeicherkraftwerk: Arbeitsblatt Technik Smart Grid Stromspeicher mit Lösung",
 "Pumpspeicherkraftwerk: Arbeitsblatt Technik zu Smart Grid und Stromspeichern mit Lösung. Die Schülerinnen und Schüler beschreiben die Funktionsweise des Pumpspeicherkraftwerks, erklären Smart Meter und Netzleitstellen und begründen, warum Stromerzeugung und Verbrauch im Gleichgewicht sein müssen. Drei Seiten mit acht Aufgaben und Lösung für Übung oder Unterrichtsreihe in der Sekundarstufe I.",
 "Arbeitsblatt Pumpspeicherkraftwerk für Technik zu Smart Grid und Stromspeichern mit Lösung",
 "Ordner _1881032 = Katalog (1,99€), PDF 3 Seiten, 8 Aufgaben, Lösung S. 3, 2. Pin, Layout F"),
("2026-12-27","19:41","elektrobauteile_e_vergleich.jpg","2105053","Technik","E",2,B["nat"],
 "Elektrobauteile: Arbeitsblatt Technik Schaltzeichen und Funktion mit Lösung",
 "Elektrobauteile: Arbeitsblatt Technik Elektrotechnik zu Schaltzeichen und Funktion, mit Lösung. Die Schülerinnen und Schüler tragen zu Batterie, LED, Relais, Transistor, Poti und LDR die Funktion ein, unterscheiden Sensoren und Aktoren und begründen, warum Schaltzeichen genormt sind. Fünf Seiten mit Bauteil-Tabelle und Lösung für Einführung oder Übung an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Elektrobauteile für Technik Elektrotechnik mit Schaltzeichen, Funktionstabelle und Lösung",
 "Ordner _2105053 = Katalog (2,99€), PDF 5 Seiten, Tabelle + 6 Fragen, Lösung S. 4-5, 2. Pin, Layout E"),
]
if __name__=="__main__":
    used=set(json.load(open('used_times.json')))
    seen=set(); bad=0
    for p in P:
        d,z,bild,mid,fach,lay,n,b,t,x,alt,pr=p
        ok = len(t)<=100 and "Lösung" in t and 300<=len(x)<=450 and "#" not in t+x and "–" not in t+x+alt and "—" not in t+x+alt and not alt.startswith("Pin:") and "Leone" not in t+x+alt
        if z in used or z in seen or z[3:] in("00","15","30","45"): ok=False
        seen.add(z)
        print(d,z,len(t),len(x),ok); bad+= (not ok)
    print("bad",bad)
    for day in ("2026-12-26","2026-12-27"):
        m=[int(p[1][:2])*60+int(p[1][3:]) for p in P if p[0]==day]
        print(day,[m[i+1]-m[i] for i in range(len(m)-1)])
