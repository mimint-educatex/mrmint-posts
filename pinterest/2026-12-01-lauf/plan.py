import json,re
B="https://raw.githubusercontent.com/mimint-educatex/mrmint-posts/main/pinterest/2026-12-01-lauf/out/"
ME,PH,TE,IN="1028087489876593708","1028087489876593709","1028087489876593710","1028087489876593711"
MA,NW,DB="540150617747437671","540150617747231926","540150617747591295"
P=[
("2026-12-02T07:26:00+01:00","prozentrechnen_a_mockup.jpg","1710473",ME,"Eigen Mathe",
"Prozentrechnen Übungen: Arbeitsblätter Mathe mit Lösungen",
"Prozentrechnen Übungen: Arbeitsblätter Mathe mit Lösungen. Die Schülerinnen und Schüler bestimmen Grundwert, Prozentwert und Prozentsatz, beschriften Prozentstreifen und rechnen mit Dreisatz und Formel, dazu Umwandeln in Bruch und Dezimalzahl und Kopfrechnen. Tipps und Expertenaufgaben sorgen für Differenzierung. 26 Seiten für Übung, Wiederholung oder Freiarbeit an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblätter Prozentrechnen Übungen für Mathe mit Prozentstreifen, Tipps und Lösungen"),
("2026-12-02T10:03:00+01:00","bildentstehung_b_nutzen.jpg","1842414",NW,"eduki Naturwiss.",
"Bildentstehung Sammellinse: Arbeitsblatt Physik Optik mit Lösung",
"Bildentstehung Sammellinse: Arbeitsblatt Physik zur Optik mit Lösung. Die Schülerinnen und Schüler konstruieren das Bild eines Gegenstands vor der Sammellinse für drei verschiedene Abstände zu 2F und F und halten fest, wie sich die Bildgröße verändert. Je näher der Gegenstand an der Linse ist, desto größer wird das Bild. Zwei Seiten für Übung oder Wiederholung der Linsenoptik an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt Bildentstehung an der Sammellinse für Physik mit Konstruktionen und Lösung"),
("2026-12-02T12:51:00+01:00","mobilitaet_paket_a_mockup.jpg","1995827",TE,"Eigen Technik, Paket",
"Mobilität Antriebe: Materialpaket Technik Ottomotor, Diesel und Elektromotor mit Lösungen",
"Mobilität Antriebe: Materialpaket Technik mit Lösungen. Die Schülerinnen und Schüler erklären Viertaktmotor und Zweitaktmotor, vergleichen Ottomotor und Dieselmotor und lernen den Elektromotor mit Stator, Rotor und Kommutator als Alternative kennen. Drei Materialien mit Infotexten, Fragen und Musterlösungen, zehn Seiten für eine Unterrichtsreihe in der Sekundarstufe I.",
"Materialpaket Mobilität für Technik mit Ottomotor, Dieselmotor, Elektromotor und Lösungen"),
("2026-12-02T16:07:00+01:00","codierung_c_einblick.jpg","1761709",DB,"eduki Digitale Bildung",
"Codierung im Alltag: Arbeitsblatt Informatik mit Lösung",
"Codierung im Alltag: Arbeitsblatt Informatik mit Lösung. Die Schülerinnen und Schüler erklären, wie Menschen Informationen austauschen, warum Zeichen erst im Zusammenhang eine Bedeutung bekommen und wie Formate wie ein Datum Daten eindeutig machen. Zum Schluss erkennen sie Codes wie QR-Code, Ampel und Verkehrszeichen. Vier Seiten mit Musterlösung für Einführung oder Vertretung an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt Codierung im Alltag für Informatik mit Formaten, Codes und Lösung"),
("2026-12-02T19:38:00+01:00","prozentsatz_c_einblick.jpg","1716810",MA,"eduki Mathe",
"Prozentsatz berechnen: Arbeitsblatt Mathe Dreisatz und Formel mit Lösung",
"Prozentsatz berechnen: Arbeitsblatt Mathe mit Lösung. Die Schülerinnen und Schüler beschriften Prozentstreifen und bestimmen den Prozentsatz bei fünf Sachaufgaben, zum Beispiel zu Stühlen, Saft, Prüfung, Umfrage und Wahl, jeweils mit Dreisatz und mit der Formel p% = W durch G. Vier Seiten mit ausführlicher Lösung für Übung oder Wiederholung an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt Prozentsatz berechnen für Mathe mit Prozentstreifen, Dreisatz, Formel und Lösung"),
("2026-12-03T07:43:00+01:00","trugbilder_a_mockup.jpg","1927490",PH,"Eigen Physik",
"Trugbilder Lichtbrechung: Arbeitsblatt Physik Optik mit Lösung",
"Trugbilder Lichtbrechung: Arbeitsblatt Physik zur Optik mit Lösung. Am Münzen-Experiment lernen die Schülerinnen und Schüler Streulicht, Lichtbrechung und optische Hebung kennen. Mit sechs Fragen erklären sie, warum die Münze im Wasser plötzlich sichtbar wird und wo der Fisch für den Angelschüler wirklich liegt. Drei Seiten mit Musterlösung für Einführung oder Vertretung in der Sekundarstufe I.",
"Arbeitsblatt Trugbilder durch Lichtbrechung für Physik Optik mit Münzen-Experiment und Lösung"),
("2026-12-03T10:21:00+01:00","internet_b_nutzen.jpg","1885600",IN,"Eigen Informatik",
"Verbindungen ins Internet: Arbeitsblatt Informatik mit Lösung",
"Verbindungen ins Internet: Arbeitsblatt Informatik mit Lösung. Ein Infotext erklärt Router, LAN und WLAN, DSL, Kabelanschluss und Glasfaser sowie Mobilfunk mit Funkmast und Funkzelle. Mit sechs Aufgaben und einer Expertenaufgabe zu 5G und LTE klären die Schülerinnen und Schüler, warum WLAN nicht das Internet ist. Zwei Seiten mit Musterlösung für Einführung oder Übung an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt Verbindungen ins Internet für Informatik mit Router, WLAN, Mobilfunk und Lösung"),
("2026-12-03T13:34:00+01:00","schraegbild_paket_a_mockup.jpg","2229365",NW,"eduki Naturwiss., Paket",
"Schrägbild zeichnen Kavalierperspektive: Materialpaket Technik Klasse 7 bis 9 mit Lösungen",
"Schrägbild zeichnen Kavalierperspektive: Materialpaket Technik Klasse 7 bis 9 mit Lösungen. Die Schülerinnen und Schüler zeichnen Körper in der Kavalierperspektive: Vorderfläche in wahrer Größe, Tiefenkanten unter 45 Grad in halber Länge, verdeckte Kanten gestrichelt. Zwei Materialien mit 15 Zeichenaufgaben von Quader bis Kreuzform für die Unterrichtsreihe technisches Zeichnen an Realschule, Gesamtschule und Oberschule.",
"Materialpaket Schrägbild zeichnen Kavalierperspektive für Technik Klasse 7 bis 9 mit Lösungen"),
("2026-12-03T16:48:00+01:00","grundwert_b_nutzen.jpg","1718080",ME,"Eigen Mathe",
"Vermehrter und verminderter Grundwert: Arbeitsblatt Mathe mit Lösung",
"Vermehrter und verminderter Grundwert: Arbeitsblatt Mathe Prozentrechnen mit Lösung. Die Schülerinnen und Schüler entscheiden bei sieben Sachaufgaben, ob der Grundwert vermehrt oder vermindert ist, und unterstreichen Signalwörter wie erhöht, Rabatt oder reduziert. Danach erfinden sie zwei eigene Sachaufgaben. Zwei Seiten mit Lösung für Übung oder Wiederholung an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt vermehrter und verminderter Grundwert für Mathe mit Signalwörtern und Lösung"),
("2026-12-03T20:04:00+01:00","schraegbild_c_einblick.jpg","2229342",NW,"eduki Naturwiss.",
"Schrägbild zeichnen: Arbeitsblatt Technik Klasse 7 bis 9 mit Lösung",
"Schrägbild zeichnen: Arbeitsblatt Technik Klasse 7 bis 9 mit Lösung. Ein Infokasten erklärt die Kavalierperspektive mit wahrer Vorderfläche und halbierten Tiefenkanten unter 45 Grad. Dann zeichnen die Schülerinnen und Schüler sieben Schrägbilder von Würfel bis U-Form mit Hilfslinien, verdeckte Kanten gestrichelt. Drei Seiten mit Lösung für Einführung oder Übung im technischen Zeichnen an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt Schrägbild zeichnen in der Kavalierperspektive für Technik Klasse 7 bis 9 mit Lösung"),
]
if __name__=="__main__":
    seen=set(json.load(open('/tmp/times_seen.json')))
    ok=True
    for i,(t,img,mid,bd,bn,ti,de,al) in enumerate(P):
        hm=t[11:16]
        probs=[]
        if len(ti)>100 or "Lösung" not in ti: probs.append("titel")
        if not 300<=len(de)<=450: probs.append(f"desc {len(de)}")
        if "#" in de+ti+al or any(c in de+ti+al for c in "–—"): probs.append("zeichen")
        if al.startswith("Pin:"): probs.append("alt")
        if hm in seen: probs.append("zeit gesehen")
        if hm[3:] in("00","15","30","45"): probs.append("rund")
        if "Leone" in de+ti+al: probs.append("name")
        print(i+1,hm,len(ti),len(de),probs); ok&=not probs
    ts=[t for t,*_ in P]
    for a,b in zip(ts,ts[1:]):
        if a[:10]==b[:10]:
            from datetime import datetime
            d=(datetime.fromisoformat(b)-datetime.fromisoformat(a)).seconds/3600
            if d<2: print("abstand",a,b); ok=False
    print("OK" if ok else "FEHLER")
