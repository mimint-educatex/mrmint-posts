import json, re
RAW = "https://raw.githubusercontent.com/mimint-educatex/mrmint-posts/main/pinterest/2026-12-11-lauf/out/"
B = dict(mathe_eigen="1028087489876593708", physik_eigen="1028087489876593709", technik_eigen="1028087489876593710",
         info_eigen="1028087489876593711", mathe_edu="540150617747437671", nawi_edu="540150617747231926", digital_edu="540150617747591295")
P = [
 ("2026-12-12T07:31:00+01:00","prozentsatz_a_mockup.jpg","1716801","mathe_eigen",
  "Prozentsatz berechnen: Arbeitsblatt Mathe Prozentstreifen und Dreisatz mit Lösung",
  "Prozentsatz berechnen: Arbeitsblatt Mathe zur Prozentrechnung mit Prozentstreifen, mit Lösung. Die Schülerinnen und Schüler tragen Prozentsatz, Prozentwert und Grundwert am Streifen ein und bestimmen den Prozentsatz anschaulich mit Tabelle und Dreisatz, etwa bei Haustieren, Laternen oder Parkplätzen. Vier Seiten mit drei Aufgabenblöcken für Einführung, Übung oder Vertretung an Realschule, Gesamtschule und Oberschule.",
  "Arbeitsblatt Prozentsatz berechnen für Mathe mit Prozentstreifen, Tabelle und Lösung"),
 ("2026-12-12T10:06:00+01:00","relais_c_einblick.jpg","2105114","nawi_edu",
  "Relais: Arbeitsblatt Technik Elektrotechnik Steuerstromkreis mit Lösung",
  "Relais: Arbeitsblatt Technik Elektrotechnik mit Lösung. Die Schülerinnen und Schüler beschriften Elektromagnet, Anker und Arbeitskontakte, erklären den Funktionsablauf in drei Schritten und unterscheiden Steuerstromkreis und Arbeitsstromkreis, bis hin zur Anwendungsaufgabe mit der Türöffner-Anlage. Drei Seiten mit fünf Aufgaben für Einführung oder Übung in der Sekundarstufe I.",
  "Arbeitsblatt Relais für Technik Elektrotechnik mit Schaltplan und Lösung"),
 ("2026-12-12T12:49:00+01:00","info7_paket_a_mockup.jpg","1888746","info_eigen",
  "Informatik: Materialpaket Klasse 7 komplette Einheit mit Lösungen",
  "Informatik: Materialpaket Klasse 7 für eine komplette Einheit, mit Lösungen. Die Schülerinnen und Schüler arbeiten zu Codierung, Caesar-Verschlüsselung, ASCII, EVA-Prinzip, Client-Server und lokalen Netzwerken, Speichermedien, Urheberrecht und KI im Alltag. 14 Materialien als Unterrichtsreihe, zur Vertretung oder für Freiarbeit an Realschule, Gesamtschule und Oberschule.",
  "Materialpaket Informatik Klasse 7 mit 14 Arbeitsblättern und Lösungen"),
 ("2026-12-12T16:02:00+01:00","stromkreis_a_mockup.jpg","2105056","technik_eigen",
  "Stromkreis: Arbeitsblatt Technik Elektrotechnik Kurzschluss mit Lösung",
  "Stromkreis: Arbeitsblatt Technik Elektrotechnik zu Aufbau und Kurzschluss, mit Lösung. Die Schülerinnen und Schüler benennen Stromquelle, Aktor und Leitung, zeichnen einen eigenen geschlossenen Stromkreis und vergleichen zwei Schaltpläne, um zu erkennen, wann ein Kurzschluss entsteht. Drei Seiten, sofort einsetzbar als Einstieg oder Übung an Realschule, Gesamtschule und Oberschule.",
  "Arbeitsblatt Stromkreis und Kurzschluss für Technik Elektrotechnik mit Lösung"),
 ("2026-12-12T19:44:00+01:00","prozentwert_b_nutzen.jpg","1716814","mathe_edu",
  "Prozentwert berechnen: Arbeitsblatt Mathe mit Dreisatz und Formel mit Lösung",
  "Prozentwert berechnen: Arbeitsblatt Mathe zur Prozentrechnung mit Dreisatz und Formel, mit Lösung. Die Schülerinnen und Schüler beschriften Prozentstreifen, rechnen mit Tabelle und Dreisatz und wenden die Formel für den Prozentwert an, zum Beispiel bei Stühlen, Brötchen oder der Mensa. Fünf Seiten mit Aufgaben und Lösungen für Übung, Wiederholung oder Vertretung an Realschule, Gesamtschule und Oberschule.",
  "Arbeitsblatt Prozentwert berechnen für Mathe mit Prozentstreifen und Lösung"),
 ("2026-12-13T07:52:00+01:00","codierung_b_nutzen.jpg","1761341","digital_edu",
  "Codes im Alltag: Arbeitsblatt Informatik Codierung Eiercode Morsecode mit Lösung",
  "Codes im Alltag: Arbeitsblatt Informatik zur Codierung, mit Lösung. Die Schülerinnen und Schüler lesen einen Text über Codes als Passwort, in der Datenbank und als Zeichensystem, entschlüsseln den Eiercode, übersetzen Wörter in Morsecode und ordnen Beispiele wie Barcode, Brailleschrift oder Autokennzeichen zu. Vier Seiten für Einführung oder Übung in der Sekundarstufe I.",
  "Arbeitsblatt Codes im Alltag für Informatik mit Eiercode, Morsecode und Lösung"),
 ("2026-12-13T10:29:00+01:00","energiesparhaeuser_a_mockup.jpg","1985082","technik_eigen",
  "Energiesparhäuser: Arbeitsblatt Technik Energietechnik Passivhaus mit Lösung",
  "Energiesparhäuser: Arbeitsblatt Technik Energietechnik mit Lösung. Die Schülerinnen und Schüler lesen einen Sachtext über Niedrigenergiehaus, Passivhaus, Nullenergiehaus und Plusenergiehaus, erklären Lüftungsanlage und Wärmetauscher und wägen Vor- und Nachteile ab. Drei Seiten mit sechs Fragen und Musterlösung für Bautechnik oder Energie im Haus an Realschule, Gesamtschule und Oberschule.",
  "Arbeitsblatt Energiesparhäuser für Technik Energietechnik mit Passivhaus und Lösung"),
 ("2026-12-13T13:08:00+01:00","elektro_paket_c_einblick.jpg","2105265","nawi_edu",
  "Elektrotechnik: Materialpaket Technik Klasse 9 und 10 mit Lösungen",
  "Elektrotechnik: Materialpaket Technik Klasse 9 und 10 mit Lösungen. Die Unterrichtsreihe führt vom Stromkreis, Ohmschen Gesetz und Einheiten umrechnen über Reihen- und Parallelschaltung bis zu Transistor, Darlington-Schaltung, Kondensator und Fehlersuche. Mehr als zehn Materialien für Einstieg, Übung und Schaltungsprojekte an Realschule, Gesamtschule und Oberschule.",
  "Materialpaket Elektrotechnik für Technik Klasse 9 und 10 mit Lösungen"),
 ("2026-12-13T15:51:00+01:00","fehlersuche_b_nutzen.jpg","2105220","nawi_edu",
  "Fehlersuche in Schaltungen: Arbeitsblatt Technik Elektrotechnik mit Lösung",
  "Fehlersuche in Schaltungen: Arbeitsblatt Technik Elektrotechnik mit Lösung. Die Schülerinnen und Schüler lernen typische Fehlerquellen wie falsch gepolte Bauteile, Wackelkontakt oder falschen Widerstandswert kennen, messen mit dem Multimeter Spannung und Durchgang und arbeiten mit einer Checkliste zur systematischen Fehlersuche. Drei Seiten für Übung oder Wiederholung in der Sekundarstufe I.",
  "Arbeitsblatt Fehlersuche in Schaltungen für Technik Elektrotechnik mit Lösung"),
 ("2026-12-13T18:22:00+01:00","lasten_c_einblick.jpg","1761730","technik_eigen",
  "Lasten und Kräfte an Gebäuden: Arbeitsblatt Technik Bautechnik mit Lösung",
  "Lasten und Kräfte an Gebäuden: Arbeitsblatt Technik Bautechnik mit Lösung. Die Schülerinnen und Schüler lesen einen Text über Eigenlasten, Verkehrslasten und Kräftegleichgewicht, beantworten acht Fragen und zeichnen Zugkraft, Druckkraft und neutrale Zone bei Biegebelastungen ein. Vier Seiten für Einführung oder Übung im Technikunterricht an Realschule, Gesamtschule und Oberschule.",
  "Arbeitsblatt Lasten und Kräfte an Gebäuden für Technik Bautechnik mit Lösung"),
]
out=[]
for z,img,id_,b,t,d,a in P:
    assert len(t)<=100 and "Lösung" in t, t
    assert 300<=len(d)<=450, (len(d),t)
    assert "#" not in d+t+a and not re.search("[–—]",d+t+a) and not a.startswith("Pin:")
    out.append(dict(dueAt=z,img=RAW+img,url="https://eduki.com/de/material/"+id_,board=B[b],boardname=b,title=t,text=d,alt=a))
json.dump(out,open("plan.json","w"),ensure_ascii=False,indent=1)
print(len(out),[len(p[5]) for p in P])
