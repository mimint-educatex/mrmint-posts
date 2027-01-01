"""Plan 03.01.2027: Texte, Boards, Zeiten (Europe/Berlin, +01:00). Aufruf: python3 plan.py prueft alles."""
import json,sys
BASE="https://raw.githubusercontent.com/mimint-educatex/mrmint-posts/main/pinterest/2027-01-03-lauf/out/"
NW,MA,MAEIG="540150617747231926","540150617747437671","1028087489876593708"
PINS=[
dict(bild="schraegbild_h.jpg",zeit="07:21",id="2229355",fach="Technik",board=NW,bname="Naturwissenschaften eduki",typ="eduki",layout="H",farbe="koralle",paket="nein",
 titel="Schrägbild zeichnen: Arbeitsblatt Technik Klasse 7 bis 9 Kavalierperspektive mit Lösung",
 text="Schrägbild zeichnen: Arbeitsblatt Technik für Klasse 7 bis 9 zur Kavalierperspektive, mit Lösung. Die Schülerinnen und Schüler ergänzen zu acht Vorderflächen das vollständige Schrägbild, vom Quader bis zur Kreuzform. Sie setzen die Tiefenkanten unter 45 Grad an, halbieren die Tiefe und stricheln verdeckte Kanten. Für Einführung und Übung im Technikunterricht an Realschule, Gesamtschule und Oberschule, zwei Seiten.",
 alt="Arbeitsblatt Schrägbild zeichnen Kavalierperspektive Technik Klasse 7 bis 9 mit Lösung, Quader mit Tiefenkante"),
dict(bild="zahlenstrahl_j.jpg",zeit="09:47",id="2229152",fach="Mathe",board=MA,bname="Mathematik eduki",typ="eduki",layout="J",farbe="violett",paket="nein",
 titel="Zahlenstrahl zeichnen: Arbeitsblatt Mathe Klasse 5 Schrittweite und Startzahl mit Lösung",
 text="Zahlenstrahl zeichnen: Arbeitsblatt Mathe für Klasse 5, mit Lösung. Die Schülerinnen und Schüler finden zu vier Zahlen die passende Schrittweite 10, 5, 2 oder 1, wählen die Startzahl und zeichnen den Zahlenstrahl auf Kästchenpapier. Eine Tabelle, ein Beispiel und die Aufgabe Wer hat recht? helfen beim Skalieren. Für Einführung und Übung in der Sekundarstufe I, zwei Seiten.",
 alt="Arbeitsblatt Zahlenstrahl zeichnen Mathe Klasse 5 mit Lösung, Schrittweite 25; 40; 50; 75"),
dict(bild="dreitafel_g.jpg",zeit="12:24",id="2261254",fach="Technik",board=NW,bname="Naturwissenschaften eduki",typ="eduki",layout="G",farbe="nacht",paket="nein",
 titel="Dreitafelprojektion: Arbeitsblatt Technik Klasse 7 bis 9 Dreitafelbild zeichnen mit Lösung",
 text="Dreitafelprojektion: Arbeitsblatt Technik für Klasse 7 bis 9 zum Dreitafelbild, mit Lösung. Die Schülerinnen und Schüler lernen Vorderansicht, Draufsicht und Seitenansicht kennen, ordnen die Ansichten im Kreuz der Rissachsen an und zeichnen drei Klötze im Maßstab 1:1 mit Bemaßung. Eine Kontrollliste hilft bei der Selbstprüfung. Für Einführung und Übung an Realschule, Gesamtschule und Oberschule, fünf Seiten.",
 alt="Arbeitsblatt Dreitafelprojektion Technik Klasse 7 bis 9 mit Lösung, Klotz mit Vorderansicht und Draufsicht"),
dict(bild="terme_i.jpg",zeit="15:18",id="2011102",fach="Mathe",board=MAEIG,bname="Mathematik eigen",typ="eigen",layout="I",farbe="petrol",paket="nein",
 titel="Terme vereinfachen: Arbeitsblatt Mathe Klasse 7 bis 9 gemischte Aufgaben mit Lösung",
 text="Terme vereinfachen: Arbeitsblatt Mathe für Klasse 7 bis 9 mit gemischten Aufgaben und Lösung. Die Schülerinnen und Schüler fassen Terme zusammen, multiplizieren und dividieren sie, lösen Plus- und Minusklammern auf und multiplizieren aus. Vier Stufen mit 36 Aufgaben führen bis zu Termen mit Dezimalzahlen. Gut zur Wiederholung vor der Klassenarbeit an Realschule, Gesamtschule und Oberschule, zwei Seiten.",
 alt="Arbeitsblatt Terme vereinfachen Mathe Klasse 7 bis 9 gemischte Aufgaben mit Lösung, Term 5 mal 2t plus 3"),
dict(bild="endstellenregeln_h.jpg",zeit="18:02",id="2263809",fach="Mathe",board=MA,bname="Mathematik eduki",typ="eduki",layout="H",farbe="sonne",paket="nein",
 titel="Endstellenregeln 2, 5 und 10: Arbeitsblatt Mathe Klasse 5 und 6 Teilbarkeit mit Lösung",
 text="Endstellenregeln 2, 5 und 10: Arbeitsblatt Mathe zur Teilbarkeit für Klasse 5 und 6, mit Lösung. Die Schülerinnen und Schüler erkennen an der Endziffer, ob eine Zahl durch 2, 5 oder 10 teilbar ist, ergänzen fehlende Ziffern, bilden Zahlen aus Ziffernkarten und begründen die Regeln. Acht Aufgaben in drei Niveaus vom Anwenden bis zum Knobeln. Für Einführung, Übung und Vertretung in der Sekundarstufe I, drei Seiten.",
 alt="Arbeitsblatt Endstellenregeln 2, 5 und 10 Teilbarkeit Mathe Klasse 5 und 6 mit Lösung, Ziffernkarten 3 4 5"),
]
DATUM="2027-01-03"
def pruefen():
    times=set(json.load(open(sys.argv[1]))) if len(sys.argv)>1 else set();ok=True
    for p in PINS:
        e=[]
        if len(p['titel'])>100 or 'Lösung' not in p['titel']:e.append('titel')
        if not 300<=len(p['text'])<=450:e.append('text %d'%len(p['text']))
        if '#' in p['text'] or any(c in p['text']+p['titel']+p['alt'] for c in '–—'):e.append('zeichen')
        if p['alt'].startswith('Pin:'):e.append('alt')
        if p['zeit'] in times or p['zeit'][3:] in('00','15','30','45'):e.append('zeit')
        print(p['bild'],len(p['titel']),len(p['text']),e or 'ok');ok&=not e
    z=[p['zeit'] for p in PINS];print(z)
    return ok
if __name__=='__main__':print(pruefen())
