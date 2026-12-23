import json
B={"nat":"540150617747231926","digi":"540150617747591295","math_e":"540150617747437671","phys":"1028087489876593709","tech":"1028087489876593710","info":"1028087489876593711"}
BN={B["nat"]:("Naturwissenschaften eduki","eduki"),B["phys"]:("Physik eigen","eigen"),B["tech"]:("Technik eigen","eigen"),B["info"]:("Informatik eigen","eigen")}
# (datum, zeit, bild, id, fach, layout, pin_nr, board, titel, text, alt, pruefung)
P=[
("2026-12-24","07:33","heizsysteme_c_einblick.jpg","1985077","Technik","C",1,B["tech"],
 "Heizsysteme im Haus: Arbeitsblatt Technik Energietechnik mit Lösung",
 "Heizsysteme im Haus: Arbeitsblatt Technik Energietechnik mit Lösung. Die Schülerinnen und Schüler lesen einen Text über Öl-Zentralheizung, Gas-Brennwertkessel, Holzpelletheizung und Wärmepumpe und erklären den Weg des Heizwassers. Außerdem vergleichen sie Endenergiebedarf und Primärenergiebedarf im Energieausweis und empfehlen eine Heizung. Drei Seiten mit sechs Fragen und Musterlösung für Übung oder Unterrichtsreihe in der Sekundarstufe I.",
 "Arbeitsblatt Heizsysteme im Haus für Technik Energietechnik mit Wärmepumpe, Pelletheizung und Lösung",
 "Ordner _1985077 = Katalog (1,99€), PDF 3 Seiten, 6 Fragen, Musterlösung S. 3"),
("2026-12-24","10:41","brennweite_e_vergleich.jpg","1827660","Physik","E",2,B["nat"],
 "Brennweite: Arbeitsblatt Physik Optik Sammellinse Brennpunkt mit Lösung",
 "Brennweite: Arbeitsblatt Physik Optik zur Sammellinse und zum Brennpunkt mit Lösung. Die Schülerinnen und Schüler lesen einen Text zur Brechung, erklären die Begriffe konvex, Brennpunkt und Brennweite und zeichnen Lichtstrahlen so, dass sie sich im Brennpunkt schneiden. Dabei vergleichen sie stark und schwach gewölbte Linsen. Drei Seiten mit fünf Aufgaben und Lösung für Einführung oder Übung in der Sekundarstufe I.",
 "Arbeitsblatt Brennweite an der Sammellinse für Physik Optik mit Zeichenaufgabe und Lösung",
 "Ordner _1827660 = Katalog (1,99€), PDF 3 Seiten, 5 Aufgaben + Zeichnung, Lösung S. 3, 2. Pin, Layout E"),
("2026-12-24","13:47","warmwasser_b_nutzen.jpg","1914443","Technik","B",1,B["nat"],
 "Warmwasser im Haus: Arbeitsblatt Technik Solarkollektor und Wärmepumpe mit Lösung",
 "Warmwasser im Haus: Arbeitsblatt Technik Energietechnik mit Lösung. Die Schülerinnen und Schüler lesen einen Text über Einzel- und Gruppenversorgung, Solarkollektoren und Wärmepumpen und beschreiben den Kreislauf der Wärmepumpe Schritt für Schritt. Sie vergleichen beide Systeme und begründen, welches zu einem Haus mit großem Dach passt. Drei Seiten mit sechs Fragen und Musterlösung für Übung oder Unterrichtsreihe in der Sekundarstufe I.",
 "Arbeitsblatt Warmwasser im Haus für Technik Energietechnik mit Solarkollektor, Wärmepumpe und Lösung",
 "Ordner _1914443 = Katalog (1,99€), PDF 3 Seiten, 6 Fragen, Musterlösung S. 3"),
("2026-12-24","16:21","codewort_e_vergleich.jpg","1957010","Informatik","E",2,B["info"],
 "Codewort Verschlüsselung: Arbeitsblatt Informatik Geheimtexte dekodieren mit Lösung",
 "Codewort Verschlüsselung: Arbeitsblatt Informatik zum Dekodieren und Enkodieren von Geheimtexten mit Lösung. Die Schülerinnen und Schüler bauen aus einem Codewort wie HUND oder PYTHON ein Geheimtextalphabet, entschlüsseln drei Texte und verschlüsseln drei weitere Sätze selbst. Vier Seiten mit Lösungen zum Vergleichen, ideal für Übung, Vertretung oder Freiarbeit in der Sekundarstufe I.",
 "Arbeitsblatt Codewort Verschlüsselung für Informatik mit Geheimtexten dekodieren und Lösung",
 "Ordner _1957010 = Katalog (2,99€), PDF 4 Seiten, 6 Texte, Lösung S. 3-4, 2. Pin, Layout E"),
("2026-12-24","19:06","energiespartipps_a_mockup.jpg","1985067","Technik","A",1,B["nat"],
 "Energiespartipps: Arbeitsblatt Technik Energietechnik Strom sparen mit Lösung",
 "Energiespartipps: Arbeitsblatt Technik Energietechnik zum Strom sparen mit Lösung. Die Schülerinnen und Schüler lesen einen Sachtext zu Stand-by-Betrieb, Kochen, Waschen und Kühlen und beantworten sechs Fragen, zum Beispiel zum Vergleich von LED-Lampe und Glühlampe. Dabei begründen sie eigene Maßnahmen mit Zahlen aus dem Text. Drei Seiten mit Musterlösung für Übung oder Vertretung an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Energiespartipps für Technik Energietechnik zum Strom sparen mit Lösung",
 "Ordner _1985067 = Katalog (1,99€), PDF 3 Seiten, 6 Fragen, Musterlösung S. 3"),
("2026-12-25","07:12","bohrmaschine_sicherheit_a_mockup.jpg","1832473","Technik","A",1,B["tech"],
 "Standbohrmaschine Sicherheit: Arbeitsblatt Technik Bohrmaschine mit Lösung",
 "Standbohrmaschine Sicherheit: Arbeitsblatt Technik mit Lösung. Die Schülerinnen und Schüler lesen die Sicherheitsregeln zur Standbohrmaschine und ordnen fünf Bildern den passenden Sicherheitshinweis zu, von Schutzbrille und zusammengebundenen Haaren bis zum fest eingespannten Werkstück. Zwei Seiten mit Lösungsblatt, sofort einsetzbar vor dem ersten Bohren in der Werkstatt an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Standbohrmaschine Sicherheit für Technik mit Bildern, Hinweisen und Lösung",
 "Ordner _1832473 = Katalog (1,99€), PDF 2 Seiten, 5 Bilder, Lösung S. 2"),
("2026-12-25","10:13","alternative_antriebe_c_einblick.jpg","1995820","Technik","C",1,B["nat"],
 "Alternative Antriebe: Arbeitsblatt Technik Elektromotor, Hybrid, Brennstoffzelle mit Lösung",
 "Alternative Antriebe: Arbeitsblatt Technik Mobilität mit Lösung. Die Schülerinnen und Schüler lesen einen Text über Elektromotor, Hybridantrieb und Brennstoffzelle, benennen Stator, Rotor und Kommutator und erklären den Unterschied zwischen Vollhybrid, Plug-in-Hybrid und Mildhybrid. Am Ende beurteilen sie, ob Elektroautos immer umweltfreundlicher sind. Drei Seiten mit sechs Fragen und Musterlösung für die Reihe Mobilität in der Sekundarstufe I.",
 "Arbeitsblatt Alternative Antriebe für Technik mit Elektromotor, Hybrid, Brennstoffzelle und Lösung",
 "Ordner _1995820 = Katalog (1,99€), PDF 3 Seiten, 6 Fragen, Musterlösung S. 3"),
("2026-12-25","12:39","lichtstrahlen_f_checkliste.jpg","1712566","Physik","F",2,B["phys"],
 "Lichtstrahlen: Arbeitsblatt Physik Optik Strahlenmodell mit Lösung",
 "Lichtstrahlen: Arbeitsblatt Physik Optik zum Strahlenmodell mit Lösung. Die Schülerinnen und Schüler lesen, wie sich Licht geradlinig ausbreitet, erklären, warum man Lichtstrahlen im Nebel sieht, und bestimmen mit Lineal und Bleistift die Position der Sonne auf einem Foto. Zwei Seiten mit drei Fragen, Zeichenaufgabe und Lösung für Einführung oder Übung an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Lichtstrahlen für Physik Optik zum Strahlenmodell mit Fragen und Lösung",
 "Ordner _1712566 = Katalog (1,99€), PDF 2 Seiten, 3 Fragen + Zeichenaufgabe, Lösung S. 2, 2. Pin, Layout F"),
("2026-12-25","15:09","widerstandswert_d_aufgabe.jpg","2105070","Technik","D",2,B["tech"],
 "Widerstandswert berechnen: Arbeitsblatt Technik Farbcode Festwiderstand mit Lösung",
 "Widerstandswert berechnen: Arbeitsblatt Technik Elektrotechnik mit Lösung. Die Schülerinnen und Schüler lesen den Farbcode eines Festwiderstands ab, berechnen Wert und Toleranz aus den vier Ringen und tragen Farbringe zu vorgegebenen Widerständen ein. Dazu gibt es Richtig-oder-falsch-Aufgaben und eine Transferaufgabe. Fünf Seiten mit Farbcode-Tabelle und Lösungsblatt für Übung oder Unterrichtsreihe an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Widerstandswert berechnen für Technik Elektrotechnik mit Farbcode und Lösung",
 "Ordner _2105070 = Katalog (2,99€), PDF 5 Seiten, 5 Aufgaben, Lösungsblatt S. 5, 2. Pin, Layout D"),
("2026-12-25","17:52","primaerenergie_b_nutzen.jpg","1849714","Technik","B",1,B["nat"],
 "Primärenergie: Arbeitsblatt Technik Energieformen bis Nutzenergie mit Lösung",
 "Primärenergie: Arbeitsblatt Technik zu den Energieformen von der Primärenergie bis zur Nutzenergie mit Lösung. Die Schülerinnen und Schüler lesen einen Text zur Energienutzungskette, unterscheiden regenerative und fossile Energieträger und ordnen Begriffe wie Sonnenenergie, Benzin, Strom aus der Steckdose und Licht in einer Tabelle ein. Drei Seiten mit vier Aufgaben und Lösung für Einführung oder Übung in der Sekundarstufe I.",
 "Arbeitsblatt Primärenergie für Technik mit Energieformen, Zuordnungstabelle und Lösung",
 "Ordner _1849714 = Katalog (1,99€), PDF 3 Seiten, 4 Aufgaben + Tabelle, Lösung S. 3"),
]
if __name__=="__main__":
    import re,datetime
    used=set(json.load(open('used_times.json')))
    seen=set(); bad=0
    for p in P:
        d,z,bild,mid,fach,lay,n,b,t,x,alt,pr=p
        ok = len(t)<=100 and "Lösung" in t and 300<=len(x)<=450 and "#" not in t+x and "–" not in t+x+alt and "—" not in t+x+alt and not alt.startswith("Pin:")
        if z in used or z in seen or z[3:] in("00","15","30","45"): ok=False
        seen.add(z)
        print(d,z,len(t),len(x),ok); bad+= (not ok)
    print("bad",bad)
    # 2h Abstand
    for day in ("2026-12-24","2026-12-25"):
        zs=[p[1] for p in P if p[0]==day]
        m=[int(a[:2])*60+int(a[3:]) for a in zs]
        print(day,[m[i+1]-m[i] for i in range(len(m)-1)])
