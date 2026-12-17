import json, re
BASE = "https://raw.githubusercontent.com/mimint-educatex/mrmint-posts/main/pinterest/2026-12-17-lauf/out/"
B = {"mathe_e":"540150617747437671","nw_e":"540150617747231926","dig_e":"540150617747591295",
     "mathe":"1028087489876593708","phys":"1028087489876593709","tech":"1028087489876593710"}
BN = {v:k for k,v in B.items()}
P = [
 dict(t="2026-12-18T07:26:00+01:00", img="teilbarkeit_test_a_mockup.jpg", id="2263890", board="mathe_e",
  title="Teilbarkeit Test: Arbeitsblatt Mathe Abschlusstest mit Lösung",
  text="Teilbarkeit Test: Arbeitsblatt Mathe als Abschlusstest, mit Lösung. Die Schülerinnen und Schüler erklären Teilbarkeitsregeln, bestimmen Teiler, füllen eine Teilbarkeitstabelle aus und ergänzen fehlende Ziffern. Dazu kommen eine Sachaufgabe und Richtig-oder-falsch-Aussagen zum Begründen. Drei Seiten mit 30 Punkten und Punkteverteilung, ideal zur Leistungskontrolle am Ende der Unterrichtsreihe an Realschule, Gesamtschule und Oberschule.",
  alt="Arbeitsblatt Teilbarkeit Test für Mathe mit 30 Punkten, Aufgaben und Lösung",
  pruef="Ordner _2263890 im Paket-ZIP = Katalog (2,99€), PDF 3 Seiten, 30 Punkte, Lösung S. 3"),
 dict(t="2026-12-18T10:19:00+01:00", img="metalle_b_nutzen.jpg", id="2557448", board="tech",
  title="Eisen- und Nichteisenmetalle unterscheiden: Arbeitsblatt Technik mit Lösung",
  text="Eisen- und Nichteisenmetalle unterscheiden: Arbeitsblatt Technik Metallbearbeitung mit Lösung. Die Schülerinnen und Schüler lesen einen Infotext zu Stahl, Aluminium, Kupfer und Messing, vergleichen Eigenschaften wie Magnetismus, Rost und Gewicht und ordnen die Metalle in eine Tabelle ein. Drei Seiten, passend als Einstieg in die Werkstoffkunde oder zur Übung an Realschule, Gesamtschule und Oberschule.",
  alt="Arbeitsblatt Eisen- und Nichteisenmetalle unterscheiden für Technik mit Tabelle und Lösung",
  pruef="Ordner _2557448 = Materialliste (2,99€), PDF 3 Seiten, Lösung S. 3"),
 dict(t="2026-12-18T12:52:00+01:00", img="lichtbrechung_b_nutzen.jpg", id="1927483", board="phys",
  title="Lichtbrechung: Arbeitsblatt Physik Optik mit Lösung",
  text="Lichtbrechung: Arbeitsblatt Physik Optik mit Lösung. Die Schülerinnen und Schüler lesen einen Text zu Einfallslot, Einfallswinkel und Brechungswinkel, beschreiben den Übergang von Luft zu Glas und von Glas zu Luft und erklären die Totalreflexion. Zwei Abbildungen zum Beschriften und sechs Fragen, drei Seiten mit Musterlösung, geeignet für Erarbeitung oder Übung in der Sekundarstufe I.",
  alt="Arbeitsblatt Lichtbrechung für Physik Optik mit Abbildungen, Fragen und Lösung",
  pruef="Ordner _1927483 = Katalog (1,99€), PDF 3 Seiten, 6 Fragen, Musterlösung S. 3, 2. Pin, neues Bild B"),
 dict(t="2026-12-18T15:44:00+01:00", img="reihen_parallel_c_einblick.jpg", id="2105088", board="nw_e",
  title="Reihenschaltung und Parallelschaltung: Arbeitsblatt Technik mit Lösung",
  text="Reihenschaltung und Parallelschaltung: Arbeitsblatt Technik Elektrotechnik mit Lösung. Die Schülerinnen und Schüler erkennen Schaltungen im Schaltplan, berechnen den Gesamtwiderstand mit den Formeln für Reihe und Parallel und entscheiden, welche Schaltung vorliegt. Vier Seiten mit fünf Aufgaben bis zur Transferaufgabe, einsetzbar zur Übung oder Vertretung an Realschule, Gesamtschule und Oberschule.",
  alt="Arbeitsblatt Reihenschaltung und Parallelschaltung für Technik Elektrotechnik mit Lösung",
  pruef="Ordner _2105088 = Katalog (2,99€), PDF 4 Seiten, 5 Aufgaben, Lösungsblatt S. 4"),
 dict(t="2026-12-18T18:37:00+01:00", img="fuegetechniken_a_mockup.jpg", id="2452155", board="tech",
  title="Fügetechniken Metall: Arbeitsblatt Technik Schrauben, Nieten, Löten mit Lösung",
  text="Fügetechniken Metall: Arbeitsblatt Technik mit Lösung. Die Schülerinnen und Schüler lesen einen Text zu Schrauben, Nieten, Löten und Schweißen, beschriften eine Schraubverbindung und sortieren Verbindungen nach lösbar und unlösbar. Drei Seiten mit Aufgaben und Lösungsvorschlägen, passend für Einführung oder Übung in der Metallbearbeitung an Realschule, Gesamtschule und Oberschule.",
  alt="Arbeitsblatt Fügetechniken Metall für Technik mit Schraubverbindung, Aufgaben und Lösung",
  pruef="Ordner _2452155 = Materialliste (2,99€), PDF 3 Seiten, Lösung S. 3"),
 dict(t="2026-12-19T07:41:00+01:00", img="quersumme_c_einblick.jpg", id="2263842", board="mathe",
  title="Quersummenregeln: Arbeitsblatt Mathe Teilbarkeit durch 3 und 9 mit Lösung",
  text="Quersummenregeln: Arbeitsblatt Mathe zur Teilbarkeit durch 3 und 9, mit Lösung. Die Schülerinnen und Schüler berechnen die Quersumme, prüfen Zahlen auf Teilbarkeit, ergänzen fehlende Ziffern und begründen die Regel in eigenen Worten. Drei Seiten in drei Niveaustufen von Grundlagen bis Knobeln, geeignet für Einführung, Übung oder Differenzierung an Realschule, Gesamtschule und Oberschule.",
  alt="Arbeitsblatt Quersummenregeln für Mathe Teilbarkeit durch 3 und 9 mit Niveaus und Lösung",
  pruef="Ordner _2263842 im Paket-ZIP = Katalog (2,99€), PDF 3 Seiten, 3 Niveaus, Lösung S. 3"),
 dict(t="2026-12-19T10:23:00+01:00", img="messschieber_ablesen_b_nutzen.jpg", id="2432970", board="nw_e",
  title="Messschieber ablesen: Arbeitsblatt Technik Messen Nonius mit Lösung",
  text="Messschieber ablesen: Arbeitsblatt Technik zur Messtechnik, mit Lösung. Die Schülerinnen und Schüler lernen das Ablesen am Nonius in drei Schritten, finden typische Ablesefehler, ordnen Messaufgaben dem Außenmessschenkel, Innenmessschenkel oder Tiefenmessstab zu und üben an Skalen. Drei Seiten zur Wiederholung oder Vertretung an Realschule, Gesamtschule und Oberschule.",
  alt="Arbeitsblatt Messschieber ablesen für Technik mit Noniusskalen, Ableseübungen und Lösung",
  pruef="Ordner _2432970 = Materialliste (2,99€), PDF 3 Seiten, Lösung S. 3"),
 dict(t="2026-12-19T13:06:00+01:00", img="eva_c_einblick.jpg", id="1780240", board="dig_e",
  title="EVA-Prinzip: Arbeitsblatt Informatik Eingabe Verarbeitung Ausgabe mit Lösung",
  text="EVA-Prinzip: Arbeitsblatt Informatik mit Lösung. Die Schülerinnen und Schüler lesen einen Text zu Eingabe, Verarbeitung und Ausgabe, erklären das Prinzip beim Menschen und am Computer und ordnen Geräte wie Tastatur, Touchpad, Bildschirm und Drucker den Spalten Eingabegeräte und Ausgabegeräte zu. Drei Seiten für den Einstieg in die Informatik in der Sekundarstufe I.",
  alt="Arbeitsblatt EVA-Prinzip für Informatik mit Eingabegeräten, Ausgabegeräten und Lösung",
  pruef="Ordner _1780240 = Katalog (1,99€), PDF 3 Seiten, 5 Fragen, Lösung S. 3, 2. Pin, neues Bild C"),
 dict(t="2026-12-19T16:17:00+01:00", img="lochkamera_b_nutzen.jpg", id="1794805", board="phys",
  title="Lochkamera: Arbeitsblatt Physik Optik Bildentstehung mit Lösung",
  text="Lochkamera: Arbeitsblatt Physik Optik mit Lösung. Die Schülerinnen und Schüler lesen einen Text zur Bildentstehung, erklären mit Lichtstrahlen, warum das Bild auf dem Kopf steht, und untersuchen den Einfluss der Lochgröße auf Helligkeit und Schärfe. Eine Abbildung mit Kerze, Blende und Schirm hilft dabei. Zwei Seiten mit sechs Fragen und Musterlösung für die Sekundarstufe I.",
  alt="Arbeitsblatt Lochkamera für Physik Optik mit Abbildung, sechs Fragen und Lösung",
  pruef="Ordner _1794805 = Katalog (1,99€), PDF 2 Seiten, 6 Fragen, Lösung S. 2, 2. Pin, neues Bild B"),
 dict(t="2026-12-19T19:28:00+01:00", img="kondensator_a_mockup.jpg", id="2105209", board="nw_e",
  title="Kondensator und RC-Glied: Arbeitsblatt Technik Elektrotechnik mit Lösung",
  text="Kondensator und RC-Glied: Arbeitsblatt Technik Elektrotechnik mit Lösung. Die Schülerinnen und Schüler lernen den Elektrolytkondensator kennen, verstehen die Ausschaltverzögerung mit Taster und Transistor und erklären, wie der Widerstand die Leuchtdauer der LED verändert. Fünf Aufgaben bis zur Transferaufgabe auf drei Seiten, passend für die Elektrotechnik an Realschule, Gesamtschule und Oberschule.",
  alt="Arbeitsblatt Kondensator und RC-Glied für Technik Elektrotechnik mit Schaltung und Lösung",
  pruef="Ordner _2105209 = Katalog (1,99€), PDF 3 Seiten, 5 Aufgaben, Lösung S. 3"),
]
for p in P:
    p["url"]="https://eduki.com/de/material/"+p["id"]; p["boardId"]=B[p["board"]]; p["image"]=BASE+p["img"]
if __name__=="__main__":
    used=set(json.load(open('/tmp/times.json')))
    seen=set(); ok=True
    for p in P:
        hm=p["t"][11:16]
        errs=[]
        if len(p["title"])>100 or "Lösung" not in p["title"]: errs.append("titel")
        if not 300<=len(p["text"])<=450: errs.append("text%d"%len(p["text"]))
        for s in (p["title"],p["text"],p["alt"]):
            if "#" in s or "—" in s or "–" in s: errs.append("zeichen")
        if p["alt"].startswith("Pin:"): errs.append("alt")
        if hm in used or hm in seen: errs.append("zeit")
        if hm[3:] in ("00","15","30","45"): errs.append("rund")
        seen.add(hm)
        print(p["t"],len(p["title"]),len(p["text"]),errs or "ok"); ok&=not errs
    print("ALLES OK" if ok else "FEHLER")
    json.dump(P,open("plan.json","w"),ensure_ascii=False,indent=1)
