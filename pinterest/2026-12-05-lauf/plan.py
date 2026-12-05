import json,sys,re
from datetime import datetime,timedelta
B="https://raw.githubusercontent.com/mimint-educatex/mrmint-posts/main/pinterest/2026-12-05-lauf/out/"
ME,PH,TE,IN="1028087489876593708","1028087489876593709","1028087489876593710","1028087489876593711"
MA,NW,DB="540150617747437671","540150617747231926","540150617747591295"
P=[
("2026-12-06T07:11:00+01:00","transistor_paket_a_mockup.jpg","2105262",TE,"Technik (eigen), Paket",
"Transistorschaltung: Materialpaket Technik Dunkelschaltung und Darlington mit Lösungen",
"Transistorschaltung: Materialpaket Technik zu Dunkelschaltung, Sensorschaltungen und Darlington mit Lösungen. Die Schülerinnen und Schüler benennen Kollektor, Basis und Emitter, untersuchen LDR und NTC als Sensoren, lesen Schaltpläne und erklären die bistabile Kippstufe. Drei Materialien für eine Unterrichtsreihe zur Elektronik an Realschule, Gesamtschule und Oberschule.",
"Materialpaket Transistorschaltung für Technik mit Dunkelschaltung, Sensoren und Lösungen"),
("2026-12-06T09:34:00+01:00","binom1_b_nutzen.jpg","1710498",MA,"Mathe (eduki)",
"Erste binomische Formel: Arbeitsblatt Mathe Einführung und Übung mit Lösung",
"Erste binomische Formel: Arbeitsblatt Mathe zur Einführung und Wiederholung mit Lösung. Nach Merkkasten und Beispiel füllen die Schülerinnen und Schüler Lücken, multiplizieren Klammern wie (a + b) zum Quadrat mit immer weniger Hilfe und prüfen in einer Zusatzaufgabe, ob die Formel auch für (b + a) gilt. Zwei Seiten für Übung oder Freiarbeit an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt erste binomische Formel für Mathe mit Merkkasten, Lückenaufgaben und Lösung"),
("2026-12-06T12:07:00+01:00","linsenkamera_b_nutzen.jpg","1794801",PH,"Physik (eigen)",
"Linsenkamera Sammellinse: Arbeitsblatt Physik Optik mit Lösung",
"Linsenkamera mit Sammellinse: Arbeitsblatt Physik zur Optik mit Lösung. Die Schülerinnen und Schüler lesen einen Infotext, vergleichen die Linsenkamera mit der Lochkamera und erklären mit Bildpunkt, Bildfleck, Lichtbündel und Strahlengang, warum ein helles und scharfes Bild entsteht. Zwei Seiten mit vier Fragen für Einführung oder Übung an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt Linsenkamera und Sammellinse für Physik Optik mit Strahlengang und Lösung"),
("2026-12-06T15:13:00+01:00","terme_mult_a_mockup.jpg","2010700",ME,"Mathematik (eigen)",
"Terme multiplizieren und dividieren: Arbeitsblatt Mathe Klasse 7 bis 9 mit Lösungen",
"Terme multiplizieren und dividieren: Arbeitsblatt Mathe Klasse 7 bis 9 mit Lösungen. Die Schülerinnen und Schüler rechnen mit Variablen und Koeffizienten, schreiben Potenzen, kürzen und beachten die Vorzeichenregeln in vier Schwierigkeitsstufen. In Expertenaufgaben finden sie Fehler und berechnen eine Rechteckfläche. Für Übung oder Freiarbeit an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt Terme multiplizieren und dividieren für Mathe Klasse 7 bis 9 mit Lösungen"),
("2026-12-06T18:38:00+01:00","binaer_b_nutzen.jpg","1762384",IN,"Informatik und Medienbildung (eigen)",
"Binärsystem umrechnen: Arbeitsblatt Informatik Binärzahlen mit Lösung",
"Binärsystem umrechnen: Arbeitsblatt Informatik zu Binärzahlen und Dezimalzahlen mit Lösung. Ein Infotext erklärt Strom an und Strom aus als 1 und 0 und zeigt die Stellenwerttafel. Danach wandeln die Schülerinnen und Schüler acht Dezimalzahlen ins Dualsystem um und acht Binärzahlen zurück. Zwei Seiten für Einführung, Übung oder Vertretung an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt Binärsystem umrechnen für Informatik mit Stellenwerttafel und Lösung"),
("2026-12-07T07:37:00+01:00","terme_paket_c_einblick.jpg","2011064",ME,"Mathematik (eigen), Paket",
"Terme vereinfachen: Materialpaket Mathe Klasse 7 bis 9 mit Lösungen",
"Terme vereinfachen: Materialpaket Mathe Klasse 7 bis 9 mit Lösungen. Die Schülerinnen und Schüler addieren, subtrahieren, multiplizieren und dividieren Terme, multiplizieren Klammern aus, lösen Plusklammern und Minusklammern auf und festigen alles mit gemischten Aufgaben. Fünf differenzierte Materialien für eine Unterrichtsreihe oder Wiederholung an Realschule, Gesamtschule und Oberschule.",
"Materialpaket Terme vereinfachen für Mathe Klasse 7 bis 9 differenziert mit Lösungen"),
("2026-12-07T09:56:00+01:00","holz_b_nutzen.jpg","1894464",NW,"Naturwissenschaften (eduki)",
"Werkstoff Holz: Arbeitsblatt Technik Klasse 7 mit Lösung",
"Werkstoff Holz: Arbeitsblatt Technik Klasse 7 zu den Holzeigenschaften mit Lösung. Die Schülerinnen und Schüler lesen über Maserung, Faserrichtung, Kernholz, Splintholz, Laubholz und Nadelholz und erklären an Alltagsfällen, warum Holz quillt, schwindet und sich verzieht. Zwei Seiten mit sechs Fragen für Einführung oder Vertretung an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt Werkstoff Holz für Technik Klasse 7 mit Infotext, Fragen und Lösung"),
("2026-12-07T12:32:00+01:00","sehen_c_einblick.jpg","1890965",NW,"Naturwissenschaften (eduki)",
"Auge und Sehen: Arbeitsblatt Physik Optik Wahrnehmung mit Lösung",
"Auge und Sehen: Arbeitsblatt Physik zur Optik und Wahrnehmung mit Lösung. Die Schülerinnen und Schüler erklären Netzhautbild, räumliches Sehen und optische Täuschungen, deuten ein Kippbild und testen mit farbig gedruckten Farbwörtern, wie das Gehirn beim Sehen mitarbeitet. Drei Seiten für Einführung, Vertretung oder Freiarbeit an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt Auge und Sehen für Physik Optik mit Kippbild, Fragen und Lösung"),
("2026-12-07T15:41:00+01:00","prozent_paket_c_einblick.jpg","1717254",MA,"Mathe (eduki), Paket",
"Prozentrechnung mit Prozentstreifen: Materialpaket Mathe mit Lösungen",
"Prozentrechnung mit Prozentstreifen: Materialpaket Mathe mit Lösungen. Die Schülerinnen und Schüler bestimmen Grundwert, Prozentwert und Prozentsatz, rechnen mit Dreisatz und Formel, vergleichen absolut und relativ und nutzen Kopiervorlagen für den Prozentstreifen. Sieben Materialien für Einführung, Übung oder eine ganze Unterrichtsreihe an Realschule, Gesamtschule und Oberschule.",
"Materialpaket Prozentrechnung mit Prozentstreifen für Mathe mit Dreisatz und Lösungen"),
("2026-12-07T19:21:00+01:00","medien_b_nutzen.jpg","1780244",DB,"Digitale Bildung (eduki)",
"Digitale Medien sinnvoll nutzen: Arbeitsblatt Medienbildung Informatik mit Lösung",
"Digitale Medien sinnvoll nutzen: Arbeitsblatt Medienbildung im Fach Informatik mit Lösung. Die Schülerinnen und Schüler unterscheiden aktive und passive Nutzung, erklären am Bild einer Waage die Balance zwischen Unterhaltung und Lernen und sammeln Ideen gegen zu viel Bildschirmzeit. Zwei Seiten für Einführung, Klassenstunde oder Vertretung an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt Digitale Medien sinnvoll nutzen für Medienbildung Informatik mit Lösung"),
]
if __name__=="__main__":
    sent=json.load(open(sys.argv[1])); ok=True
    since=datetime(2026,11,22)
    used={r[0][-5:] for r in sent if datetime.strptime("2026-"+r[0],"%Y-%m-%d %H:%M")>=since}
    ts=[p[0][11:16] for p in P]
    for i,(t,img,mid,bd,bn,ti,de,al) in enumerate(P):
        e=[]
        if len(ti)>100 or "Lösung" not in ti: e.append("titel %d"%len(ti))
        if not 300<=len(de)<=450: e.append("desc %d"%len(de))
        if any(c in ti+de+al for c in "#–—") or " - " in ti+al: e.append("zeichen")
        if al.startswith("Pin:"): e.append("alt")
        if t[11:16] in used or ts.count(t[11:16])>1 or t[14:16] in("00","15","30","45") or not "07:00"<=t[11:16]<="21:15": e.append("zeit")
        for u in ts:
            pass
        day=[datetime.fromisoformat(p[0]) for p in P if p[0][:10]==t[:10]]
        if any(0<abs((x-datetime.fromisoformat(t)).total_seconds())<7200 for x in day): e.append("abstand")
        print(i,len(ti),len(de),e); ok&=not e
    print("OK" if ok else "FEHLER", len(used))
