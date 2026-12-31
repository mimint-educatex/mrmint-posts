import json,re,sys
B={"nat":("540150617747231926","Naturwissenschaften eduki","eduki"),"dig":("540150617747591295","Digitale Bildung eduki","eduki"),"ma":("540150617747437671","Mathematik eduki","eduki"),"tech":("1028087489876593710","Technik eigen","eigen"),"info":("1028087489876593711","Informatik eigen","eigen")}
R=" an Realschule, Gesamtschule und Oberschule."
# zeit, bild, id, fach, layout, farbe, board, paket, titel, text, alt, thema laut Blatt/Katalog, pruefung
P=[
("2027-01-01T20:09","lichtbrechung_g.jpg","1927483","Physik","G","nacht","nat","nein","Lichtbrechung: Arbeitsblatt Physik Optik Einfallswinkel und Brechungswinkel mit Lösung",
"Lichtbrechung: Arbeitsblatt Physik Optik mit Lösung. Die Schülerinnen und Schüler lesen, wie Licht beim Übergang von Luft in Wasser oder Glas gebrochen wird, klären Einfallslot, Einfallswinkel und Brechungswinkel, erklären die Totalreflexion und beschriften zwei Abbildungen. Drei Seiten mit sechs Fragen und Musterlösung für Einführung oder Übung"+R,
"Arbeitsblatt Lichtbrechung für Physik Optik mit Rätselfrage zum gebrochenen Lichtstrahl und Lösung","Lichtbrechung","PDF 3 Seiten, 6 Fragen + 2 Abbildungen, Lösung S. 3, Strahl A richtig (zum Lot)"),
("2027-01-01T10:52","binom1_i.jpg","1710498","Mathe","I","koralle","ma","nein","Erste binomische Formel: Arbeitsblatt Mathe Einführung und Wiederholung mit Lösung",
"Erste binomische Formel: Arbeitsblatt Mathe zur Einführung und Wiederholung, mit Lösung. Die Schülerinnen und Schüler starten mit einem Merkkasten und Lückenaufgaben, multiplizieren Klammern dann mit weniger Hilfe aus und wenden die Formel zuletzt frei an. Eine Zusatzaufgabe lässt sie (a + b)² und (b + a)² vergleichen. Geeignet für Übung, Freiarbeit oder Vertretung"+R,
"Arbeitsblatt Erste binomische Formel für Mathe mit Behauptung zum Prüfen, Merkkasten und Lösung","Erste binomische Formel (Katalog, Merkkasten)","PDF 2 Seiten, 3 Aufgaben + Zusatz, Lösung S. 2, Behauptung falsch (2ab fehlt)"),
("2027-01-01T13:46","holz_h.jpg","1894464","Technik","H","petrol","nat","nein","Werkstoff Holz: Arbeitsblatt Technik Klasse 7 Eigenschaften und Faserrichtung mit Lösung",
"Werkstoff Holz: Arbeitsblatt Technik Klasse 7 zu den Eigenschaften von Holz, mit Lösung. Die Schülerinnen und Schüler lesen über Maserung, Faserrichtung, Laubholz und Nadelholz und erklären, warum Holz arbeitet, also quillt und schwindet. Dazu begründen sie, wie man ein Holzschild im Freien schützt. Sachtext mit sechs Fragen für Einführung oder Vertretung"+R,
"Arbeitsblatt Werkstoff Holz für Technik Klasse 7 mit Frage zur klemmenden Holztür und Lösung","Werkstoff Holz","PDF 2 Seiten, 6 Fragen, Lösung S. 2, Klasse 7 laut Katalog, Quellen richtig"),
("2027-01-01T16:43","vierecke_j.jpg","2082290","Mathe","J","violett","ma","nein","Vierecke erkennen und benennen: Arbeitsblatt Mathe Vierecksarten mit Lösung",
"Vierecke erkennen und benennen: Arbeitsblatt Mathe zu den Vierecksarten, mit Lösung. Die Schülerinnen und Schüler benennen Rechteck, Quadrat, Raute, Parallelogramm, Trapez und Drachen, untersuchen Winkel und Seiten in einer Tabelle und erkennen auch gedrehte Vierecke. Zum Schluss zeichnen sie selbst. Fünf Seiten mit drei Schwierigkeitsstufen für Übung oder Freiarbeit"+R,
"Arbeitsblatt Vierecke erkennen und benennen für Mathe mit Lupe auf einem Viereck und Lösung","Vierecke erkennen und benennen","PDF 5 Seiten, 5 Aufgaben, Lösung S. 5, Figur 4b 3 = Trapez"),
("2027-01-02T16:26","reihe_parallel_g.jpg","2105088","Technik","G","sonne","tech","nein","Reihenschaltung und Parallelschaltung: Arbeitsblatt Technik Widerstand berechnen mit Lösung",
"Reihenschaltung und Parallelschaltung: Arbeitsblatt Technik Elektrotechnik mit Lösung. Die Schülerinnen und Schüler erkennen beide Schaltungsarten im Schaltplan, berechnen den Gesamtwiderstand mit den passenden Formeln und entscheiden, welche Schaltung zu einem Ergebnis gehört. Vier Seiten mit fünf Aufgaben und Lösungsblatt für Einführung oder Übung"+R,
"Arbeitsblatt Reihenschaltung und Parallelschaltung für Technik mit Schaltplan zum Erkennen und Lösung","Reihen- und Parallelschaltung","PDF 4 Seiten, 5 Aufgaben, Lösung S. 4, Schaltplan parallel"),
("2027-01-02T07:57","ki_alltag_i.jpg","1905034","Informatik","I","petrol","dig","nein","KI im Alltag verstehen: Arbeitsblatt Informatik Künstliche Intelligenz mit Lösung",
"KI im Alltag verstehen: Arbeitsblatt Informatik zu Künstlicher Intelligenz, mit Lösung. Die Schülerinnen und Schüler entscheiden bei acht Situationen, ob KI dahintersteckt, ergänzen Lücken zu Apps wie Spotify und lesen, warum TikTok genau dieses Video zeigt. Am Ende beurteilen sie, wer davon profitiert. Vier Aufgaben in drei Niveaustufen für Informatik und Medienbildung in der Sekundarstufe I.",
"Arbeitsblatt KI im Alltag verstehen für Informatik mit Behauptung zum Taschenrechner und Lösung","KI im Alltag verstehen","PDF 5 Seiten, 4 Aufgaben, 3 Stufen, Lösung S. 4-5, Taschenrechner = kein KI"),
("2027-01-02T10:38","bruchrechnung_h.jpg","1736914","Mathe","H","koralle","ma","ja","Bruchrechnung: Materialpaket Mathe Wiederholung und Vertretung mit Lösungen",
"Bruchrechnung: Materialpaket Mathe zur Wiederholung, mit Lösungen. Die Schülerinnen und Schüler erweitern und kürzen Brüche, wandeln gemischte Zahlen um und addieren, subtrahieren, multiplizieren und dividieren Brüche. Merkkästen mit Beispielen helfen beim selbstständigen Üben. Vier Arbeitsblätter für Wiederholung, Freiarbeit oder Vertretungsstunden"+R,
"Materialpaket Bruchrechnung für Mathe mit Aufgabe ein Halb plus ein Drittel und Lösungen","Bruchrechnung (Katalog, 4 Material-Ordner)","ZIP 4 Material-Ordner, Lösungen, 1/2 + 1/3 = 5/6"),
("2027-01-02T13:54","transistortechnik_j.jpg","2105262","Technik","J","violett","nat","ja","Transistortechnik: Materialpaket Technik Elektrotechnik Transistorschaltungen mit Lösungen",
"Transistortechnik: Materialpaket Technik Elektrotechnik mit Lösungen. Die Schülerinnen und Schüler beschriften Kollektor, Basis und Emitter, erklären Dunkelschaltung und Schwellenspannung und untersuchen Darlington-Schaltung, bistabile Kippstufe und Schaltungen mit Sensoren wie LDR und NTC. Drei Materialien für Unterrichtsreihe oder Prüfungsvorbereitung"+R,
"Materialpaket Transistortechnik für Technik mit Schaltzeichen des Transistors und Lösungen","Transistortechnik (Katalog, 3 Material-Ordner)","ZIP 3 Material-Ordner (2105121, 2105127, 2433420), Basis = Anschluss 3 laut Lösung"),
("2027-01-01T07:34","schatten_g.jpg","1745625","Physik","G","nacht","nat","nein","Schatten: Arbeitsblatt Physik Optik Kernschatten und Halbschatten mit Lösung",
"Schatten: Arbeitsblatt Physik Optik zu Kernschatten und Halbschatten, mit Lösung. Die Schülerinnen und Schüler lesen, wie Schatten entstehen, unterscheiden die Schattenbereiche bei zwei Lichtquellen und beantworten fünf Fragen. In der Zeichenaufgabe konstruieren sie die Schatten zweier Autoscheinwerfer hinter einer Litfaßsäule. Zwei Seiten für Einführung oder Übung"+R,
"Arbeitsblatt Schatten für Physik Optik mit zwei Lampen, Kernschatten, Halbschatten und Lösung","Schatten","PDF 2 Seiten, 5 Fragen + Konstruktion, Lösung S. 2, Punkt B im Kernschatten"),
("2027-01-02T19:33","binaersystem_i.jpg","1762384","Informatik","I","petrol","info","nein","Binärsystem: Arbeitsblatt Informatik Dezimalzahlen und Binärzahlen umwandeln mit Lösung",
"Binärsystem: Arbeitsblatt Informatik zum Umwandeln von Zahlen, mit Lösung. Die Schülerinnen und Schüler lesen, warum Computer nur mit 0 und 1 arbeiten, und nutzen eine Stellenwerttabelle als Hilfe. Dann schreiben sie acht Dezimalzahlen als Binärzahlen und wandeln acht Binärzahlen zurück. Zwei Seiten für Einführung, Übung oder Vertretung in der Sekundarstufe I.",
"Arbeitsblatt Binärsystem für Informatik mit Behauptung zur Binärzahl 1011 und Lösung","Binärsystem - Umwandeln von Zahlen (Katalog)","PDF 2 Seiten, 16 Umrechnungen, Lösung S. 2, 1011 = 11 stimmt"),
]
P.sort(key=lambda p:p[0])
if __name__=='__main__':
    from datetime import datetime,timedelta
    D='/tmp/claude-tool-results/752ccefb-eb51-5388-bf18-d084f3410934/';alt=set();txt=[]
    for f in('toolu_01GATVMhcQdMWDEdT3SQpza2-4e27a550.txt',):
        for r in json.load(open(D+f)):
            for e in r.get('edges',[]):
                t=datetime.fromisoformat(e['node']['dueAt'][:19])+timedelta(hours=1);txt.append((t,e['node']['text'][:70]))
                if t>datetime(2026,12,17):alt.add(t.strftime('%H:%M'))
    for p in P:
        T,X,A=p[8],p[9],p[10];f=[]
        if len(T)>100 or 'Lösung' not in T:f.append('titel')
        if not 300<=len(X)<=450:f.append('text')
        if re.search('[#–—]',T+X+A) or 'Pin:' in A:f.append('zeichen')
        if p[0][11:] in alt:f.append('zeit')
        print(p[0],p[1],len(T),len(X),f)
        for t,x in txt:
            if t>datetime.fromisoformat(p[0])-timedelta(days=14) and T.split(':')[0].split()[0].lower() in x.lower():print('   14T?',t,x)
