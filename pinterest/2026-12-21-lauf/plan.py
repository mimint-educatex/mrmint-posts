import json,re
B={"math_e":"540150617747437671","nat":"540150617747231926","digi":"540150617747591295","math":"1028087489876593708","phys":"1028087489876593709","tech":"1028087489876593710","info":"1028087489876593711"}
BN={"540150617747437671":("Mathematik eduki","eduki"),"540150617747231926":("Naturwissenschaften eduki","eduki"),"540150617747591295":("Digitale Bildung eduki","eduki"),"1028087489876593709":("Physik eigen","eigen"),"1028087489876593710":("Technik eigen","eigen")}
P=[
("2026-12-22","07:44","stromversorgung_a_mockup.jpg","1883826","Technik","A","neu",B["nat"],
 "Stromversorgung im Haus: Arbeitsblatt Technik Energietechnik mit Lösung",
 "Stromversorgung im Haus: Arbeitsblatt Technik Energietechnik mit Lösung. Die Schülerinnen und Schüler lesen einen Sachtext über Hauptverteilerkasten, Energiezähler, Stromkreise, Sicherungen und FI-Schutzschalter und beantworten dazu acht Fragen, von der Einheit Kilowattstunde bis zur Energieeffizienzklasse. Zwei Seiten mit Text, Aufgaben und Musterlösung für Einführung, Übung oder Vertretung in der Sekundarstufe I.",
 "Arbeitsblatt Stromversorgung im Haus für Technik mit Sachtext, acht Aufgaben und Lösung"),
("2026-12-22","10:31","sehschwaechen_f_checkliste.jpg","1849729","Physik","F","neu",B["phys"],
 "Sehschwächen: Arbeitsblatt Physik Optik Kurzsichtigkeit und Weitsichtigkeit mit Lösung",
 "Sehschwächen: Arbeitsblatt Physik Optik zu Kurzsichtigkeit und Weitsichtigkeit mit Lösung. Die Schülerinnen und Schüler lesen einen Text zum Auge, beantworten sechs Fragen zu Hornhaut, Augenlinse, Netzhaut und Augapfellänge und beschriften zwei Abbildungen. Dabei lernen sie, wann konkave Linsen und wann konvexe Linsen als Brille helfen. Drei Seiten für Einführung oder Übung in der Sekundarstufe I.",
 "Arbeitsblatt Sehschwächen für Physik Optik zu Kurzsichtigkeit und Weitsichtigkeit mit Lösung"),
("2026-12-22","13:12","elektrischer_strom_b_nutzen.jpg","2105040","Technik","B","neu",B["tech"],
 "Elektrischer Strom: Arbeitsblatt Technik Elektrotechnik Grundlagen mit Lösung",
 "Elektrischer Strom: Arbeitsblatt Technik Elektrotechnik Grundlagen mit Lösung. Die Schülerinnen und Schüler erarbeiten, was Elektronen, Leiter und Isolatoren sind, sortieren Stoffe in eine Tabelle und tragen im Stromkreis Pluspol, Minuspol und Stromrichtung ein. Acht Aufgaben auf drei Seiten mit Lösungsblatt, ideal als Einstieg in die Elektrotechnik an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Elektrischer Strom für Technik Elektrotechnik mit Leiter, Isolator, Stromkreis und Lösung"),
("2026-12-22","16:08","geheimtext_e_vergleich.jpg","1888736","Informatik","E","neu",B["digi"],
 "Geheimtext entschlüsseln: Arbeitsblatt Informatik Caesar-Verschlüsselung mit Lösung",
 "Geheimtext entschlüsseln: Arbeitsblatt Informatik zur Caesar-Verschlüsselung mit Lösung. Die Schülerinnen und Schüler knacken Geheimtexte mit der Verschiebung 7 und 13, verschlüsseln selbst einen Satz mit Verschiebung 5 und tauschen in der Expertenaufgabe eigene Geheimschriften mit dem Nachbarn aus. Zwei Seiten mit Lösung, passend für Übung, Vertretung oder Freiarbeit in der Sekundarstufe I.",
 "Arbeitsblatt Geheimtext entschlüsseln für Informatik mit Caesar-Verschlüsselung und Lösung"),
("2026-12-22","19:36","darlington_c_einblick.jpg","2105127","Technik","C","neu",B["nat"],
 "Darlington Schaltung: Arbeitsblatt Technik Transistor und Kippstufe mit Lösung",
 "Darlington Schaltung: Arbeitsblatt Technik Elektrotechnik mit Lösung. Die Schülerinnen und Schüler erklären, wie zwei Transistoren hintereinander ein Signal verstärken, und untersuchen die bistabile Kippstufe mit zwei LEDs und zwei Tastern. Dazu gibt es Verständnisfragen, Transferaufgaben und Schaltpläne. Drei Seiten mit Musterlösung für die Unterrichtsreihe Transistortechnik an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Darlington Schaltung und bistabile Kippstufe für Technik mit Schaltplänen und Lösung"),
("2026-12-23","07:27","einheiten_umrechnen_a_mockup.jpg","2105045","Technik","A","neu",B["tech"],
 "Einheiten umrechnen: Arbeitsblatt Technik Elektrotechnik Volt, Ampere, Ohm mit Lösung",
 "Einheiten umrechnen: Arbeitsblatt Technik Elektrotechnik mit Lösung. Die Schülerinnen und Schüler ordnen Spannung, Stromstärke und Widerstand ihren Einheiten zu und rechnen mit den Vorsilben kilo, Mega und milli um, zum Beispiel von Kiloohm in Ohm oder Milliampere in Ampere. Drei Seiten mit Rechenaufgaben und Lösungsblatt für Übung oder Unterrichtsreihe Elektrotechnik in der Sekundarstufe I.",
 "Arbeitsblatt Einheiten umrechnen für Technik Elektrotechnik mit Volt, Ampere, Ohm und Lösung"),
("2026-12-23","10:14","dreisatz_formel_d_aufgabe.jpg","1716810","Mathe","D","neu",B["math_e"],
 "Prozentsatz mit Dreisatz und Formel: Arbeitsblatt Mathe Prozentstreifen mit Lösung",
 "Prozentsatz mit Dreisatz und Formel: Arbeitsblatt Mathe Prozentrechnung mit Lösung. Die Schülerinnen und Schüler beschriften Prozentstreifen und berechnen den Prozentsatz bei fünf Sachaufgaben von Stühlen über Zitronensaft bis zur Wahl, einmal mit Dreisatz und einmal mit der Formel Prozentwert durch Grundwert. Vier Seiten mit Lösung, ideal zur Übung oder Vertretung an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Prozentsatz mit Dreisatz und Formel für Mathe mit Prozentstreifen und Lösung"),
("2026-12-23","12:58","leds_in_reihe_e_vergleich.jpg","2105084","Technik","E","neu",B["nat"],
 "LEDs in Reihe: Arbeitsblatt Technik Elektrotechnik Vorwiderstand berechnen mit Lösung",
 "LEDs in Reihe: Arbeitsblatt Technik Elektrotechnik zum Vorwiderstand berechnen mit Lösung. Die Schülerinnen und Schüler addieren die Schwellenspannungen mehrerer LEDs, rechnen den Strom von Milliampere in Ampere um und bestimmen den Widerstand in vier Schritten. Vier Seiten mit Beispiel, Rechenaufgaben und Lösungsblatt für Übung oder Unterrichtsreihe an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt LEDs in Reihe für Technik Elektrotechnik mit Vorwiderstand berechnen und Lösung"),
("2026-12-23","15:33","bildkonstruktion_d_aufgabe.jpg","1842414","Physik","D","neu",B["phys"],
 "Bildkonstruktion Sammellinse: Arbeitsblatt Physik Optik Strahlengang mit Lösung",
 "Bildkonstruktion Sammellinse: Arbeitsblatt Physik Optik mit Lösung. Die Schülerinnen und Schüler konstruieren mit Strahlengängen das Bild für drei Gegenstandspositionen vor der Linse und vergleichen anschließend, wie sich Bildgröße und Abstand zur Linse verändern. Zwei Seiten mit Konstruktionsaufgaben, Lösung und Merksatz für Übung oder Unterrichtsreihe Optik in der Sekundarstufe I.",
 "Arbeitsblatt Bildkonstruktion an der Sammellinse für Physik Optik mit Strahlengang und Lösung"),
("2026-12-23","18:41","veraenderbare_widerstaende_b_nutzen.jpg","2105075","Technik","B","neu",B["tech"],
 "Veränderbare Widerstände: Arbeitsblatt Technik Poti, LDR, NTC, PTC mit Lösung",
 "Veränderbare Widerstände: Arbeitsblatt Technik Elektrotechnik mit Lösung. Die Schülerinnen und Schüler ordnen Schaltzeichen zu, vergleichen Potentiometer, LDR, NTC und PTC in einer Tabelle, entscheiden bei Aussagen zwischen wahr und falsch und planen als Transferaufgabe eine Kälte-Warnung mit Sensor. Vier Seiten mit Lösungsblatt für Übung oder Unterrichtsreihe an Realschule, Gesamtschule und Oberschule.",
 "Arbeitsblatt Veränderbare Widerstände für Technik mit Poti, LDR, NTC, PTC und Lösung"),
]
R="https://raw.githubusercontent.com/mimint-educatex/mrmint-posts/main/pinterest/2026-12-21-lauf/out/"
out=[];ok=True
import collections
for dt,t,img,mid,fach,lay,tt,b,ti,de,alt in P:
    pr=[]
    if len(ti)>100 or "Lösung" not in ti: pr.append("titel")
    if not 300<=len(de)<=450: pr.append("desc %d"%len(de))
    if "#" in de+ti or "–" in de+ti+alt or "—" in de+ti+alt or " - " in de+ti: pr.append("zeichen")
    if alt.startswith("Pin:"): pr.append("alt")
    if "Leone" in de+ti+alt: pr.append("leone")
    if t[-2:] in("00","15","30","45"): pr.append("zeit")
    if pr: ok=False; print(img,pr)
    out.append(dict(datum=dt,zeit=t,bild=img,url=R+img,mid=mid,fach=fach,layout=lay,board=b,board_name=BN[b][0],board_typ=BN[b][1],titel=ti,text=de,alt=alt,link="https://eduki.com/de/material/"+mid,
      dueAt=f"{dt}T{t}:00+01:00"))
print("ok",ok, collections.Counter(o['board_typ'] for o in out))
json.dump(out,open("plan.json","w"),ensure_ascii=False,indent=1)
