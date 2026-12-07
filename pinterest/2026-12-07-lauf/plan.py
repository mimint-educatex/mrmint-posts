import json,sys,re
from datetime import datetime
B="https://raw.githubusercontent.com/mimint-educatex/mrmint-posts/main/pinterest/2026-12-07-lauf/out/"
ME,PH,TE,IN="1028087489876593708","1028087489876593709","1028087489876593710","1028087489876593711"
MA,NW,DB,VE="540150617747437671","540150617747231926","540150617747591295","540150617747591293"
P=[
("2026-12-08T07:14:00+01:00","technik9_paket_a_mockup.jpg","1995836",TE,"Technik (eigen), Paket",
"Energietechnik und Bautechnik: Materialpaket Technik Klasse 9 mit Lösungen",
"Energietechnik und Bautechnik: Materialpaket Technik Klasse 9 mit Lösungen. Die Schülerinnen und Schüler erarbeiten Stromnetz, Smart Grid, Heizsysteme, Wärmedämmung und Energiesparhäuser, vergleichen Ottomotor, Dieselmotor und Elektroantrieb und untersuchen Lasten, Kräfte und Mauerverbände. 15 Materialien für Unterrichtsreihen oder Vertretung an Realschule, Gesamtschule und Oberschule.",
"Materialpaket Energietechnik und Bautechnik für Technik Klasse 9 mit Lösungen"),
("2026-12-08T09:49:00+01:00","vierecksarten_a_mockup.jpg","2082290",MA,"Mathe (eduki)",
"Vierecksarten: Arbeitsblatt Mathe Vierecke erkennen und benennen mit Lösung",
"Vierecksarten: Arbeitsblatt Mathe zum Erkennen und Benennen von Vierecken mit Lösung. Die Schülerinnen und Schüler unterscheiden Quadrat, Rechteck, Raute, Parallelogramm, Trapez und Drachen, untersuchen rechte Winkel und parallele Seiten und zeichnen Vierecke ins Kästchenraster. Fünf Aufgaben für Einführung oder Übung in Geometrie an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt Vierecksarten für Mathe mit Eigenschaften, Zeichenaufgaben und Lösung"),
("2026-12-08T12:21:00+01:00","streuung_b_nutzen.jpg","1712567",PH,"Physik (eigen)",
"Reflexion, Streuung und Absorption: Arbeitsblatt Physik Optik mit Lösung",
"Reflexion, Streuung und Absorption: Arbeitsblatt Physik zur Optik mit Lösung. Die Schülerinnen und Schüler lesen, was passiert, wenn Licht auf Gegenstände trifft, erklären, warum wir beleuchtete Körper sehen, und ordnen Reflexion, Streuung, Absorption und Durchlassen passenden Bildern zu. Zwei Seiten für Einführung, Übung oder Vertretung an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt Reflexion, Streuung und Absorption für Physik Optik mit Lösung"),
("2026-12-08T15:36:00+01:00","urheberrecht_a_mockup.jpg","1996319",DB,"Digitale Bildung (eduki)",
"Urheberrecht: Arbeitsblatt Medienbildung Informatik Klasse 5 mit Lösung",
"Urheberrecht: Arbeitsblatt Medienbildung im Fach Informatik für Klasse 5 mit Lösung. An der Geschichte von Max klären die Schülerinnen und Schüler, wer Urheber ist, welche Bilder sie in einem Referat nutzen dürfen und wozu eine Quellenangabe dient, dazu gibt es Aufgaben mit Wahr oder Falsch. Drei Seiten für Einführung, Klassenstunde oder Vertretung in der Sekundarstufe I.",
"Arbeitsblatt Urheberrecht für Medienbildung Informatik Klasse 5 mit Lösung"),
("2026-12-08T18:53:00+01:00","binom_paket_c_einblick.jpg","1714830",ME,"Mathematik (eigen), Paket",
"Binomische Formeln: Materialpaket Mathe Klasse 8 mit Lösungen",
"Binomische Formeln: Materialpaket Mathe Klasse 8 zum Einführen, Üben und Faktorisieren mit Lösungen. Die Schülerinnen und Schüler füllen Lücken zur ersten, zweiten und dritten binomischen Formel, rechnen mit immer weniger Hilfe und verwandeln Summen wieder in Produkte aus Klammern. Fünf Materialien für eine Unterrichtsreihe oder Wiederholung an Realschule, Gesamtschule und Oberschule.",
"Materialpaket binomische Formeln für Mathe Klasse 8 mit Übungen und Lösungen"),
("2026-12-09T07:49:00+01:00","bruch_paket_b_nutzen.jpg","1736914",VE,"Vertretung (eduki), Paket",
"Bruchrechnung wiederholen: Materialpaket Mathe Klasse 5 und 6 mit Lösungen",
"Bruchrechnung wiederholen: Materialpaket Mathe Klasse 5 und 6 mit Lösungen. Die Schülerinnen und Schüler erweitern und kürzen Brüche, wandeln gemischte Zahlen um und addieren, subtrahieren, multiplizieren und dividieren Brüche nach Merkkasten und Beispiel. Vier Materialien für Übung, Freiarbeit, Förderunterricht oder Vertretung an Realschule, Gesamtschule und Oberschule.",
"Materialpaket Bruchrechnung für Mathe Klasse 5 und 6 zur Wiederholung mit Lösungen"),
("2026-12-09T10:17:00+01:00","bohrerarten_a_mockup.jpg","1967074",NW,"Naturwissenschaften (eduki)",
"Bohrerarten: Arbeitsblatt Technik Holzbohrer und Metallbohrer mit Lösung",
"Bohrerarten: Arbeitsblatt Technik zu Holzbohrer, Metallbohrer, Senker und Forstnerbohrer mit Lösung. Die Schülerinnen und Schüler lesen einen Infotext, erklären Zentrierspitze und Spitzenwinkel, unterscheiden Drehzahl und Vorschub und wählen für Alltagsfälle den passenden Bohrer. Sechs Fragen auf vier Seiten für Einführung oder Vertretung an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt Bohrerarten für Technik mit Holzbohrer, Metallbohrer und Lösung"),
("2026-12-09T13:03:00+01:00","kommunikation_b_nutzen.jpg","1939529",IN,"Informatik und Medienbildung (eigen)",
"Mündliche und schriftliche Kommunikation: Arbeitsblatt Informatik mit Lösung",
"Mündliche und schriftliche Kommunikation: Arbeitsblatt Informatik zur Medienbildung mit Lösung. Die Schülerinnen und Schüler erklären Mimik, Gestik und Tonfall, vergleichen Gespräch, Brief, E-Mail und Chat und begründen, warum bei Textnachrichten leichter Missverständnisse entstehen. Zwei Seiten mit sechs Fragen für Einführung, Klassenstunde oder Vertretung in der Sekundarstufe I.",
"Arbeitsblatt mündliche und schriftliche Kommunikation für Informatik mit Lösung"),
("2026-12-09T16:27:00+01:00","finsternis_b_nutzen.jpg","1764819",NW,"Naturwissenschaften (eduki)",
"Sonnenfinsternis und Mondfinsternis: Arbeitsblatt Physik Optik mit Lösung",
"Sonnenfinsternis und Mondfinsternis: Arbeitsblatt Physik zur Optik mit Lösung. Die Schülerinnen und Schüler erklären mit Kernschatten und Halbschatten, wie beide Finsternisse entstehen, begründen, warum eine Sonnenfinsternis nur an wenigen Orten zu sehen ist, und beschriften zwei Abbildungen. Zwei Seiten für Einführung, Übung oder Vertretung an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt Sonnenfinsternis und Mondfinsternis für Physik Optik mit Lösung"),
("2026-12-09T20:14:00+01:00","werkzeuge_c_einblick.jpg","2387234",TE,"Technik (eigen)",
"Werkzeuge Metallbearbeitung: Arbeitsblatt Technik Klasse 8 mit Lösung",
"Werkzeuge Metallbearbeitung: Arbeitsblatt Technik Klasse 8 mit Fotoübersicht und Lösung. Die Schülerinnen und Schüler ordnen Messschieber, Reißnadel, Körner, Säge, Feile und Gewindebohrer den Arbeitsschritten zu, wählen das passende Werkzeug und bringen die Fertigung in die richtige Reihenfolge. Drei Seiten für Einführung oder Wiederholung an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt Werkzeuge Metallbearbeitung für Technik Klasse 8 mit Lösung"),
]
if __name__=="__main__":
    sent=json.load(open(sys.argv[1])); ok=True
    used={datetime.fromisoformat(s[0]).strftime('%H:%M') for s in sent if s[0]>='2026-11-24'}
    times=[]
    for t,img,i,b,bn,ti,tx,al in P:
        h=t[11:16]; times.append(h)
        errs=[]
        if len(ti)>100 or 'Lösung' not in ti: errs.append('titel %d'%len(ti))
        if not 300<=len(tx)<=450: errs.append('text %d'%len(tx))
        if re.search('[#–—]',ti+tx+al) or al.startswith('Pin:'): errs.append('zeichen')
        if h in used or h[3:] in ('00','15','30','45') or not '07:00'<=h<='21:15': errs.append('zeit')
        if errs: ok=False
        print(h,i,len(ti),len(tx),errs)
    for d in ('2026-12-08','2026-12-09'):
        m=[int(p[0][11:13])*60+int(p[0][14:16]) for p in P if p[0].startswith(d)]
        if len(m)!=5 or min(b-a for a,b in zip(m,m[1:]))<120: ok=False; print('abstand',d)
    if len(set(times))!=10: ok=False
    print('OK' if ok else 'FEHLER')
