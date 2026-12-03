import json,sys
from datetime import datetime
B="https://raw.githubusercontent.com/mimint-educatex/mrmint-posts/main/pinterest/2026-12-03-lauf/out/"
ME,PH,TE,IN="1028087489876593708","1028087489876593709","1028087489876593710","1028087489876593711"
MA,NW,DB="540150617747437671","540150617747231926","540150617747591295"
P=[
("2026-12-04T07:19:00+01:00","bohr_paket_a_mockup.jpg","1832478",TE,"Eigen Technik, Paket",
"Bohrmaschinenführerschein: Materialpaket Technik Standbohrmaschine mit Lösungen",
"Bohrmaschinenführerschein: Materialpaket Technik zur Standbohrmaschine mit Lösungen. Die Schülerinnen und Schüler beschriften die Bauteile, ordnen Sicherheitshinweise den passenden Bildern zu und bringen die Arbeitsschritte beim Bohren in die richtige Reihenfolge. Dazu gibt es eine Urkunde. Vier Materialien für die Einführung in der Technikwerkstatt an Realschule, Gesamtschule und Oberschule.",
"Materialpaket Bohrmaschinenführerschein für Technik zur Standbohrmaschine mit Lösungen"),
("2026-12-04T09:42:00+01:00","terme_addieren_a_mockup.jpg","2010680",MA,"eduki Mathe",
"Terme addieren und subtrahieren: Arbeitsblatt Mathe Klasse 7 bis 9 mit Lösungen",
"Terme addieren und subtrahieren: Arbeitsblatt Mathe Klasse 7 bis 9 mit Lösungen. Die Schülerinnen und Schüler fassen gleichartige Terme mit Variablen zusammen und vereinfachen Schritt für Schritt in vier Schwierigkeitsstufen. Expertenaufgaben mit fehlenden Gliedern und Rechteckumfang sorgen für Differenzierung. Fünf Seiten für Übung, Wiederholung oder Freiarbeit an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt Terme addieren und subtrahieren für Mathe Klasse 7 bis 9 differenziert mit Lösungen"),
("2026-12-04T12:26:00+01:00","lichtquellen_b_nutzen.jpg","1712558",PH,"Eigen Physik",
"Lichtquellen und Lichtempfänger: Arbeitsblatt Physik Optik mit Lösung",
"Lichtquellen und Lichtempfänger: Arbeitsblatt Physik zur Optik mit Lösung. Die Schülerinnen und Schüler lesen einen kurzen Infotext, erklären beide Begriffe in eigenen Worten und sortieren Beispiele wie Sonne, Kerze, Auge, Kamera und Solarzelle nach natürlicher Lichtquelle, künstlicher Lichtquelle und Empfänger. Zwei Seiten für Einführung oder Vertretung an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt Lichtquellen und Lichtempfänger für Physik Optik mit Infotext und Lösung"),
("2026-12-04T15:21:00+01:00","speichern_b_nutzen.jpg","1860923",DB,"eduki Digitale Bildung",
"Daten speichern: Arbeitsblatt Informatik Speichermedien, Server und Cloud mit Lösung",
"Daten speichern: Arbeitsblatt Informatik zu Speichermedien, Server und Cloud mit Lösung. Ein Infotext stellt Festplatte, USB-Stick, Server und Cloud-Dienste vor. In fünf Aufgaben unterscheiden die Schülerinnen und Schüler lokale und zentrale Datenspeicherung, nennen Vorteile und Nachteile und denken über Datenschutz nach. Zwei Seiten für Einführung oder Vertretung an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt Daten speichern für Informatik mit Speichermedien, Server, Cloud und Lösung"),
("2026-12-04T19:07:00+01:00","linfkt2_c_einblick.jpg","1971824",ME,"Eigen Mathe",
"Lineare Funktionen wiederholen: Arbeitsblatt Mathe Teil 2 mit Lösungen",
"Lineare Funktionen wiederholen: Arbeitsblatt Mathe Teil 2 mit Lösungen. Die Schülerinnen und Schüler geben parallele und senkrechte Geraden an, tragen Punkte ins Koordinatensystem ein, zeichnen Graphen mit Steigungsdreieck und y-Achsenabschnitt und bestimmen die Geradengleichung aus zwei Punkten. Sieben Seiten mit fünf Aufgaben für Übung oder Wiederholung vor der Klassenarbeit in der Sekundarstufe I.",
"Arbeitsblatt Lineare Funktionen wiederholen für Mathe mit Graphen, Geradengleichung und Lösungen"),
("2026-12-05T07:04:00+01:00","optik_paket_c_einblick.jpg","1728151",NW,"eduki Naturwiss., Paket",
"Optik Unterrichtsreihe: Materialpaket Physik Licht, Schatten und Linsen mit Lösungen",
"Optik Unterrichtsreihe: Materialpaket Physik zu Licht, Schatten und Linsen mit Lösungen. Die Schülerinnen und Schüler untersuchen Lichtquellen, Streuung und Reflexion, konstruieren Spiegelbilder, erklären Lichtbrechung und Finsternisse und zeichnen Strahlengänge an Lochkamera und Sammellinse. 20 Materialien für die komplette Unterrichtsreihe an Realschule, Gesamtschule und Oberschule.",
"Materialpaket Optik für Physik mit 20 Materialien zu Licht, Schatten, Linsen und Lösungen"),
("2026-12-05T09:28:00+01:00","binom3_b_nutzen.jpg","1711439",MA,"eduki Mathe",
"Dritte binomische Formel: Arbeitsblatt Mathe Einführung und Übung mit Lösung",
"Dritte binomische Formel: Arbeitsblatt Mathe zur Einführung und Wiederholung mit Lösung. Nach Merkkasten und Beispiel füllen die Schülerinnen und Schüler Lücken, multiplizieren Klammern wie (a + b) mal (a - b) mit immer weniger Hilfe und wenden die Formel zum Schluss selbstständig an. Zwei Seiten mit drei Aufgaben für Übung oder Freiarbeit an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt dritte binomische Formel für Mathe mit Merkkasten, Lückenaufgaben und Lösung"),
("2026-12-05T11:53:00+01:00","dreitafel_paket_c_einblick.jpg","2261259",TE,"Eigen Technik, Paket",
"Dreitafelprojektion: Materialpaket Technik Klasse 7 bis 9 mit Lösungen",
"Dreitafelprojektion: Materialpaket Technik Klasse 7 bis 9 mit Lösungen. Die Schülerinnen und Schüler lernen Vorderansicht, Draufsicht und Seitenansicht kennen, übertragen Körper aus dem Raumbild in die drei Ansichten, bemaßen ihre Zeichnungen und lösen eine Umkehraufgabe. Zwei Materialien mit neun Arbeitsblattseiten für Einführung und Übung im technischen Zeichnen an Realschule, Gesamtschule und Oberschule.",
"Materialpaket Dreitafelprojektion für Technik Klasse 7 bis 9 mit Zeichenaufgaben und Lösungen"),
("2026-12-05T15:49:00+01:00","lan_a_mockup.jpg","1860864",IN,"Eigen Informatik",
"Lokale Netzwerke: Arbeitsblatt Informatik Peer-to-Peer und Client-Server mit Lösung",
"Lokale Netzwerke: Arbeitsblatt Informatik zu Peer-to-Peer und Client-Server mit Lösung. Die Schülerinnen und Schüler erklären, was ein LAN ist, vergleichen die Vorteile und Nachteile beider Netzwerkarten, beschriften Abbildungen und skizzieren ein eigenes Netz mit vier Computern und zwei Druckern. Drei Seiten für Einführung oder Übung zum Thema Computernetzwerke in der Sekundarstufe I.",
"Arbeitsblatt Lokale Netzwerke für Informatik mit Peer-to-Peer, Client-Server und Lösung"),
("2026-12-05T18:56:00+01:00","farbcode_b_nutzen.jpg","2105070",NW,"eduki Naturwiss.",
"Widerstand Farbcode: Arbeitsblatt Technik Elektrotechnik mit Lösung",
"Widerstand Farbcode: Arbeitsblatt Technik zur Elektrotechnik mit Lösung. Mit Infotext und Farbcode-Tabelle bestimmen die Schülerinnen und Schüler Werte und Toleranz von Festwiderständen, tragen Farbringe für vorgegebene Ohm-Werte ein, prüfen Aussagen und lösen eine Transferaufgabe zur LED-Schaltung. Fünf Seiten mit Lösungsblatt für Einführung oder Übung an Realschule, Gesamtschule und Oberschule.",
"Arbeitsblatt Widerstand Farbcode für Technik mit Tabelle, Farbringen und Lösung"),
]
if __name__=="__main__":
    seen=set(json.load(open(sys.argv[1]))); ok=True; ts=[p[0] for p in P]
    for i,(t,img,mid,bd,bn,ti,de,al) in enumerate(P):
        hm=t[11:16]; pr=[]
        if len(ti)>100 or "Lösung" not in ti: pr.append("titel")
        if not 300<=len(de)<=450: pr.append(f"desc {len(de)}")
        if "#" in de+ti+al or any(c in de+ti+al for c in "–—") or " - " in ti: pr.append("zeichen")
        if al.startswith("Pin:"): pr.append("alt")
        if hm in seen: pr.append("zeit gesehen")
        if hm[3:] in("00","15","30","45") or not "07:00"<=hm<="21:15": pr.append("zeit")
        if "Leone" in de+ti+al: pr.append("name")
        print(i+1,hm,len(ti),len(de),pr); ok&=not pr
    if len({t[11:16] for t in ts})!=len(ts): ok=False
    for a,b in zip(ts,ts[1:]):
        if a[:10]==b[:10] and (datetime.fromisoformat(b)-datetime.fromisoformat(a)).total_seconds()<7200: print("abstand",a,b); ok=False
    print("OK" if ok else "FEHLER")
