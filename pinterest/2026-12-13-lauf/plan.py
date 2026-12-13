import json, re, datetime as dt
from zoneinfo import ZoneInfo
RAW = "https://raw.githubusercontent.com/mimint-educatex/mrmint-posts/main/pinterest/2026-12-13-lauf/out/"
B = dict(mathe_eigen="1028087489876593708", physik_eigen="1028087489876593709", technik_eigen="1028087489876593710",
         info_eigen="1028087489876593711", mathe_edu="540150617747437671", nawi_edu="540150617747231926", digital_edu="540150617747591295")
P = [
 ("2026-12-14T07:21:00+01:00","anreissen_a_mockup.jpg","2557474","technik_eigen",
  "Anreißen und Körnen: Arbeitsblatt Technik Metallbearbeitung mit Lösung",
  "Anreißen und Körnen: Arbeitsblatt Technik zur Metallbearbeitung, mit Lösung. Die Schülerinnen und Schüler lesen, wie Reißnadel, Stahlmaßstab, Anschlagwinkel und Körner eingesetzt werden, benennen die Werkzeuge, ordnen sechs Arbeitsschritte und begründen, warum vor dem Bohren gekörnt wird. Zwei Seiten für Einführung oder Vertretung in der Werkstatt an Realschule, Gesamtschule und Oberschule.",
  "Arbeitsblatt Anreißen und Körnen für Technik Metallbearbeitung mit Lösung"),
 ("2026-12-14T09:43:00+01:00","binom2_a_mockup.jpg","1710492","mathe_edu",
  "Zweite binomische Formel: Arbeitsblatt Mathe Einführung und Übung mit Lösung",
  "Zweite binomische Formel: Arbeitsblatt Mathe zur Einführung und Übung, mit Lösung. Die Schülerinnen und Schüler füllen zuerst Lücken zu (a - b)², rechnen dann mit weniger Hilfe und wenden die Formel auf Terme mit Variablen an. Eine Zusatzaufgabe vergleicht (b - a)² mit (a - b)². Zwei Seiten für Einstieg, Übung oder Wiederholung der binomischen Formeln in der Sekundarstufe I.",
  "Arbeitsblatt Zweite binomische Formel für Mathe mit Lückenaufgaben und Lösung"),
 ("2026-12-14T12:17:00+01:00","sammellinse_paket_c_einblick.jpg","2381737","physik_eigen",
  "Sammellinse: Materialpaket Physik Optik mit Lösungen",
  "Sammellinse: Materialpaket Physik Optik mit Lösungen. Die Schülerinnen und Schüler erkunden die Linsenkamera, bestimmen Brennpunkt und Brennweite und konstruieren mit den besonderen Lichtstrahlen, wie ein Bild bei verschiedenen Gegenstandsabständen entsteht. Vier Materialien zu optischen Linsen und Strahlengang als Unterrichtsreihe oder Übung an Realschule, Gesamtschule und Oberschule.",
  "Materialpaket Sammellinse für Physik Optik mit vier Materialien und Lösungen"),
 ("2026-12-14T15:26:00+01:00","medien_a_mockup.jpg","1767939","digital_edu",
  "Digitale Medien: Arbeitsblatt Medienbildung Informatik mit Lösung",
  "Digitale Medien: Arbeitsblatt Medienbildung und Informatik zur Mediennutzung, mit Lösung. Die Schülerinnen und Schüler lesen einen kurzen Sachtext, nennen digitale Medien und Apps, erklären den Unterschied zwischen Gerät und Anwendung und ordnen Begriffe wie Tablet, Browser oder TikTok zu. Zwei Seiten als Einstieg, für Vertretung oder Freiarbeit in der Sekundarstufe I.",
  "Arbeitsblatt Digitale Medien und ihre Nutzung für Medienbildung mit Lösung"),
 ("2026-12-14T18:49:00+01:00","bohren_c_einblick.jpg","2557463","nawi_edu",
  "Bohren und Senken: Arbeitsblatt Technik Metallbearbeitung mit Lösung",
  "Bohren und Senken: Arbeitsblatt Technik zur Metallbearbeitung, mit Lösung. Die Schülerinnen und Schüler erkennen den Metallbohrer, lösen typische Probleme beim Bohren in Stahl, prüfen Aussagen zu Drehzahl und Kegelsenker und finden Fehler an der Tischbohrmaschine. Drei Seiten mit Lesetext und Aufgaben für Einführung oder Werkstattunterricht an Realschule, Gesamtschule und Oberschule.",
  "Arbeitsblatt Bohren und Senken in Metall für Technik mit Lösung"),
 ("2026-12-15T07:36:00+01:00","zuordnungen_paket_a_mockup.jpg","1720926","mathe_eigen",
  "Zuordnungen und Prozentrechnung: Materialpaket Mathe mit Lösungen",
  "Zuordnungen und Prozentrechnung: Materialpaket Mathe mit Lösungen. Die Schülerinnen und Schüler arbeiten zu proportionalen und antiproportionalen Zuordnungen, Dreisatz, Grundwert, Prozentwert und Prozentsatz und nutzen Tabellen und Prozentstreifen als Grundvorstellung. Elf Materialien mit gestuften Aufgaben für Unterrichtsreihe, Übung und Freiarbeit an Realschule, Gesamtschule und Oberschule.",
  "Materialpaket Zuordnungen und Prozentrechnung für Mathe mit Lösungen"),
 ("2026-12-15T10:02:00+01:00","schatten_b_nutzen.jpg","1745625","nawi_edu",
  "Kernschatten und Halbschatten: Arbeitsblatt Physik Optik mit Lösung",
  "Kernschatten und Halbschatten: Arbeitsblatt Physik Optik mit Lösung. Die Schülerinnen und Schüler lesen, wie Schatten durch geradlinige Lichtausbreitung entstehen, erklären den Unterschied bei zwei Lichtquellen und konstruieren die Schattenbereiche zweier Scheinwerfer. Zwei Seiten mit Lesetext, fünf Fragen und Zeichenaufgabe für Einführung oder Übung in der Sekundarstufe I.",
  "Arbeitsblatt Kernschatten und Halbschatten für Physik Optik mit Lösung"),
 ("2026-12-15T12:54:00+01:00","feilen_b_nutzen.jpg","2489093","technik_eigen",
  "Feilen in der Metallbearbeitung: Arbeitsblatt Technik mit Lösung",
  "Feilen in der Metallbearbeitung: Arbeitsblatt Technik mit Lösung. Die Schülerinnen und Schüler unterscheiden Metallfeile und Raspel, lösen ein Fachbegriff-Rätsel zu Heft, Angel und Schlichten, wählen die passende Feilenform mit Hieb und finden Fehler beim Arbeiten mit Aluminium. Drei Seiten für Einführung, Übung oder Vertretung an Realschule, Gesamtschule und Oberschule.",
  "Arbeitsblatt Feilen in der Metallbearbeitung für Technik mit Lösung"),
 ("2026-12-15T16:13:00+01:00","codes_paket_b_nutzen.jpg","1781196","info_eigen",
  "Codes und Codierung: Materialpaket Informatik mit Lösungen",
  "Codes und Codierung: Materialpaket Informatik mit Lösungen. Die Schülerinnen und Schüler entdecken Codes im Alltag wie Eiercode und Morsecode, verstehen, wie Informationen verschlüsselt dargestellt werden, rechnen Zahlen ins Binärsystem um und übersetzen Texte mit dem ASCII-Code. Vier Materialien für eine kurze Unterrichtsreihe, Übung oder Freiarbeit in der Sekundarstufe I.",
  "Materialpaket Codes und Codierung für Informatik mit Lösungen"),
 ("2026-12-15T19:57:00+01:00","faktorisieren_c_einblick.jpg","1768034","mathe_edu",
  "Binomische Formeln faktorisieren: Arbeitsblatt Mathe Klasse 7 und 8 mit Lösung",
  "Binomische Formeln faktorisieren: Arbeitsblatt Mathe Klasse 7 und 8 mit Lösung. Die Schülerinnen und Schüler lesen Merkkästen mit Beispielen und wandeln Terme zurück in Klammern um, erst mit der ersten und zweiten, dann mit der dritten binomischen Formel. 18 Terme auf zwei Arbeitsseiten plus Lösungsblatt, für Übung oder Wiederholung an Realschule, Gesamtschule und Oberschule.",
  "Arbeitsblatt Binomische Formeln faktorisieren für Mathe Klasse 7 und 8 mit Lösung"),
]
import json as j, sys
sent = j.loads(j.load(open(sys.argv[1]))[0]["text"])["edges"]
tz = ZoneInfo("Europe/Berlin")
used = set()
for e in sent:
    n = e["node"]
    if n["channelService"] == "pinterest":
        used.add(dt.datetime.fromisoformat(n["dueAt"].replace("Z", "+00:00")).astimezone(tz).strftime("%H:%M"))
times = [p[0][11:16] for p in P]
assert len(set(times)) == 10 and not set(times) & used, set(times) & used
for t in times:
    assert t[3:] not in ("00","15","30","45") and "07:00" <= t <= "21:15", t
for day in ("2026-12-14","2026-12-15"):
    m = [int(p[0][11:13])*60+int(p[0][14:16]) for p in P if p[0].startswith(day)]
    assert len(m) == 5 and all(b-a >= 120 for a,b in zip(m, m[1:])), m
out = []
for z,img,id_,b,t,d,a in P:
    assert len(t) <= 100 and "Lösung" in t, t
    assert 300 <= len(d) <= 450, (len(d), t)
    assert "#" not in d+t+a and not re.search("[–—]", d+t+a) and " - " not in t+a and not a.startswith("Pin:")
    out.append(dict(dueAt=z, img=RAW+img, url="https://eduki.com/de/material/"+id_, board=B[b], boardname=b, title=t, text=d, alt=a))
j.dump(out, open("plan.json","w"), ensure_ascii=False, indent=1)
print(len(out), [len(p[5]) for p in P], len(used))
