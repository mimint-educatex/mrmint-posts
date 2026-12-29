import json,random
U="https://raw.githubusercontent.com/mimint-educatex/mrmint-posts/main/pinterest/2026-12-29-lauf/out/"
B={"nat":("540150617747231926","Naturwissenschaften eduki","eduki"),"dig":("540150617747591295","Digitale Bildung eduki","eduki"),
   "phys":("1028087489876593709","Physik eigen","eigen"),"tech":("1028087489876593710","Technik eigen","eigen"),"info":("1028087489876593711","Informatik eigen","eigen")}
# (bild, id, fach, layout, pin_nr, board, titel, text, alt, pruefung)
P=[
("metallwerkzeuge_e_vergleich.jpg","2387234","Technik","E",2,"tech",
 "Metallwerkzeuge: Arbeitsblatt Technik Werkzeuge der Metallbearbeitung zuordnen mit Lösung",
 "Metallwerkzeuge: Arbeitsblatt Technik zur Metallbearbeitung mit Lösung. Auf einer Bildübersicht lernen die Schülerinnen und Schüler Messschieber, Reißnadel, Körner, Feile, Gewindebohrer und weitere Werkzeuge kennen, ordnen sie Situationen zu und bringen Arbeitsschritte in die richtige Reihenfolge. Drei Seiten mit drei Aufgaben für Einführung, Übung oder Vertretung an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Metallwerkzeuge für Technik mit Werkzeugübersicht, Zuordnung und Lösung",
 "Ordner _2387234 = Katalog (2,99€), PDF 3 Seiten, 3 Aufgaben, Lösung S. 3, 2. Pin, Layout E"),
("mondfinsternis_d_aufgabe.jpg","1764819","Physik","D",3,"phys",
 "Mondfinsternis: Arbeitsblatt Physik Optik Sonnenfinsternis Kernschatten und Halbschatten mit Lösung",
 "Mondfinsternis: Arbeitsblatt Physik Optik mit Lösung. Die Schülerinnen und Schüler lesen einen Text über Sonne, Erde und Mond, erklären mit Kernschatten und Halbschatten, wie Mondfinsternis und Sonnenfinsternis entstehen, und ordnen zwei Bilder den richtigen Begriffen zu. Zwei Seiten mit drei Aufgaben für Einführung oder Übung in der Sekundarstufe I.",
 "Arbeitsblatt Mondfinsternis für Physik Optik mit Kernschatten, Bildzuordnung und Lösung",
 "Ordner _1764819 = Katalog (1,99€), PDF 2 Seiten, 3 Fragen + Bildzuordnung, Lösung S. 2, 3. Pin, Layout D"),
("metallbohrer_d_aufgabe.jpg","2557463","Technik","D",2,"nat",
 "Metallbohrer: Arbeitsblatt Technik Bohren und Senken in Metall mit Lösung",
 "Metallbohrer: Arbeitsblatt Technik zum Bohren und Senken in Metall mit Lösung. Die Schülerinnen und Schüler erkennen Metall-, Holz- und Steinbohrer, entscheiden bei typischen Problemen, was zu tun ist (Körnen, Drehzahl, Bohröl, Kegelsenker), prüfen Aussagen auf richtig oder falsch und finden Fehler bei einer Schülerin. Drei Seiten für Übung oder Unterrichtsreihe an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Metallbohrer für Technik mit Bohrerarten, Tabelle und Lösung",
 "Ordner _2557463 = Katalog (2,99€), PDF 3 Seiten, 4 Aufgaben, Lösung S. 3, 2. Pin, Layout D"),
("eiercode_e_vergleich.jpg","1761341","Informatik","E",2,"dig",
 "Eiercode: Arbeitsblatt Informatik Codes im Alltag Morsecode entschlüsseln mit Lösung",
 "Eiercode: Arbeitsblatt Informatik zu Codes im Alltag mit Lösung. Die Schülerinnen und Schüler lesen den Erzeugercode auf dem Ei, erkennen Haltungsform, Land und Bundesland, schreiben Wörter in Morsecode und entschlüsseln Morsezeichen. Außerdem ordnen sie Codes wie Passwort, Barcode und Brailleschrift ein. Aufgaben und Lösung für Einführung, Übung oder Vertretung in der Sekundarstufe I.",
 "Arbeitsblatt Eiercode für Informatik mit Morsecode, Codes im Alltag und Lösung",
 "Ordner _1761341 = Katalog (2,99€), PDF 4 Seiten, Aufgaben S. 1-2, Lösung S. 4 (S. 3 mit Namen im Kopf nicht gezeigt), 2. Pin, Layout E"),
("kurzschluss_f_checkliste.jpg","2105056","Technik","F",2,"tech",
 "Kurzschluss: Arbeitsblatt Technik Elektrotechnik Stromkreis und Aktor mit Lösung",
 "Kurzschluss: Arbeitsblatt Technik Elektrotechnik mit Lösung. Die Schülerinnen und Schüler beschreiben Stromquelle, Aktor und Leitung eines geschlossenen Stromkreises, zeichnen einen eigenen Schaltplan, vergleichen zwei Schaltpläne und erklären, warum ein Kurzschluss gefährlich ist. Drei Seiten mit Verständnisfragen, Zeichenaufgabe und Lösung für Einführung oder Übung an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Kurzschluss für Technik Elektrotechnik mit Stromkreis, Schaltplänen und Lösung",
 "Ordner _2105056 = Katalog (1,99€), PDF 3 Seiten, 4 Fragen + Zeichen- und Vergleichsaufgabe + 3 Aufgaben, Lösung S. 3, 2. Pin, Layout F"),
("lichtstrahlen_sammellinse_e_vergleich.jpg","1842405","Physik","E",3,"phys",
 "Besondere Lichtstrahlen: Arbeitsblatt Physik Optik Sammellinse Bildkonstruktion mit Lösung",
 "Besondere Lichtstrahlen: Arbeitsblatt Physik Optik zur Sammellinse mit Lösung. Die Schülerinnen und Schüler beschriften Linsenebene, Brennpunkt, optische Achse und Brennweite, zeichnen Parallelstrahl, Mittelpunktstrahl und Brennpunktstrahl und konstruieren das Bild eines Baumes. Vier Seiten mit vier Aufgaben für Übung oder Unterrichtsreihe in der Sekundarstufe I.",
 "Arbeitsblatt Besondere Lichtstrahlen für Physik Optik mit Sammellinse, Strahlengang und Lösung",
 "Ordner _1842405 = Katalog (2,99€), PDF 4 Seiten, 4 Aufgaben, Lösung S. 3-4, 3. Pin, Layout E"),
("reissnadel_f_checkliste.jpg","2557474","Technik","F",2,"nat",
 "Reißnadel und Körner: Arbeitsblatt Technik Metall anreißen vor dem Bohren mit Lösung",
 "Reißnadel und Körner: Arbeitsblatt Technik zum Anreißen in der Metallbearbeitung mit Lösung. Die Schülerinnen und Schüler lesen, warum Mias Bohrloch verrutscht, erkennen Werkzeuge wie Anschlagwinkel und Schlosserhammer, ordnen die Arbeitsschritte vom Anreißen bis zum Bohren und beantworten Denkfragen. Zwei Seiten für Einführung oder Übung an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Reißnadel und Körner für Technik Metall anreißen mit Arbeitsschritten und Lösung",
 "Ordner _2557474 = Katalog (2,99€), PDF 2 Seiten, 3 Aufgaben, Lösung S. 2, 2. Pin, Layout F"),
("ssd_hdd_d_aufgabe.jpg","1910715","Informatik","D",2,"dig",
 "SSD und HDD: Arbeitsblatt Informatik Speichermedien Vergleich Tabelle mit Lösung",
 "SSD und HDD: Arbeitsblatt Informatik zu Speichermedien mit Lösung. Die Schülerinnen und Schüler lesen einen Text über USB-Stick, SD-Karte, HDD, SSD und Cloud-Speicher und füllen eine Vergleichstabelle zu Funktionsweise, Vorteilen und Nachteilen aus. Drei Seiten mit Lösung, einsetzbar für Einführung, Übung oder Vertretung in der Sekundarstufe I.",
 "Arbeitsblatt SSD und HDD für Informatik mit Vergleichstabelle der Speichermedien und Lösung",
 "Ordner _1910715 = Katalog (1,99€) Vergleich von Speichermedien, PDF 3 Seiten (Dateiname Daten Speichern II), 5 Medien, Lösung S. 3, 2. Pin, Layout D"),
("passivhaus_e_vergleich.jpg","1985082","Technik","E",2,"nat",
 "Passivhaus: Arbeitsblatt Technik Energiesparhäuser Nullenergiehaus Plusenergiehaus mit Lösung",
 "Passivhaus: Arbeitsblatt Technik Energietechnik mit Lösung. Die Schülerinnen und Schüler lesen einen Sachtext über Niedrigenergiehaus, Passivhaus, Nullenergiehaus und Plusenergiehaus, erklären Wärmebedarf, Lüftungsanlage und Wärmetauscher und wägen Vor- und Nachteile ab. Drei Seiten mit sechs Fragen und Musterlösung für Übung oder Unterrichtsreihe an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Passivhaus für Technik Energietechnik mit Energiesparhäusern und Lösung",
 "Ordner _1985082 = Katalog (1,99€), PDF 3 Seiten, 6 Fragen, Musterlösung S. 3, 2. Pin, Layout E"),
("metallfeile_d_aufgabe.jpg","2489093","Technik","D",2,"tech",
 "Metallfeile: Arbeitsblatt Technik Feilen Hieb und Raspel unterscheiden mit Lösung",
 "Metallfeile: Arbeitsblatt Technik zum Feilen in der Metallbearbeitung mit Lösung. Die Schülerinnen und Schüler unterscheiden Feile und Raspel, lösen ein Fachbegriff-Rätsel, wählen die passende Feile nach Querschnitt und Hieb und finden Fehler beim Feilen einer Alu-Kante. Drei Seiten für Einführung oder Übung an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Metallfeile für Technik mit Feile und Raspel, Fachbegriff-Rätsel und Lösung",
 "Ordner _2489093 = Katalog (2,99€), PDF 3 Seiten, 4 Aufgaben, Lösung S. 3, 2. Pin, Layout D"),
]
def times(seed):
    used=set(json.load(open('/tmp/used_times.json')))
    rnd=random.Random(seed); out=[]
    for day in range(2):
        for slot in [(7,0,8,40),(10,0,11,40),(13,0,14,40),(16,0,17,40),(19,0,21,10)]:
            while True:
                m=rnd.randint(slot[0]*60+slot[1],slot[2]*60+slot[3])
                t="%02d:%02d"%(m//60,m%60)
                if m%15 and t not in used and t not in out: break
            out.append(t)
    return out
if __name__=="__main__":
    T=times(5); print(T)
    bad=[]
    for p in P:
        t,x,a=p[6],p[7],p[8]
        if len(t)>100 or "Lösung" not in t: bad.append(("titel",t,len(t)))
        if not 300<=len(x)<=450: bad.append(("text",p[0],len(x)))
        for s in (t,x,a):
            if "#" in s or "–" in s or "—" in s or "Leone" in s: bad.append(("zeichen",p[0]))
        if a.startswith("Pin:"): bad.append(("alt",p[0]))
    print(bad)
