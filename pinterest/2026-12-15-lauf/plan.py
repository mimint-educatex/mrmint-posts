import json,re,sys
RAW="https://raw.githubusercontent.com/mimint-educatex/mrmint-posts/main/pinterest/2026-12-15-lauf/out/"
B={"mathe_e":"1028087489876593708","phys_e":"1028087489876593709","tech_e":"1028087489876593710","info_e":"1028087489876593711",
   "mathe_g":"540150617747437671","nawi_g":"540150617747231926","digi_g":"540150617747591295"}
P=[
dict(img="zuordnungen_a_mockup.jpg",id="1709208",board="mathe_e",t="2026-12-16T07:34:00+01:00",
 titel="Proportionale und antiproportionale Zuordnungen: Arbeitsblätter Mathe mit Lösungen",
 text="Proportionale und antiproportionale Zuordnungen: Arbeitsblätter Mathe mit Lösungen. Die Schülerinnen und Schüler ergänzen Wertetabellen, entscheiden bei Sachsituationen wie Gärtnern, Stoff und Benzin, ob proportional, antiproportional oder keins von beidem vorliegt, und zeichnen passende Schaubilder. Mit Tipps auf 18 Seiten, sofort einsetzbar für Übung, Wiederholung oder Vertretung an Realschule, Gesamtschule und Oberschule.",
 alt="Arbeitsblätter Proportionale und antiproportionale Zuordnungen für Mathe mit Tabellen, Schaubildern und Lösungen"),
dict(img="ausmultiplizieren_c_einblick.jpg",id="2011058",board="mathe_g",t="2026-12-16T10:08:00+01:00",
 titel="Terme ausmultiplizieren: Arbeitsblatt Mathe Klasse 7 bis 9 mit Lösung",
 text="Terme ausmultiplizieren: Arbeitsblatt Mathe Klasse 7 bis 9 zur Übung, mit Lösung. Die Schülerinnen und Schüler multiplizieren den Faktor vor der Klammer mit jedem Glied, achten auf Vorzeichen bei negativen Faktoren und suchen in Expertenaufgaben Fehler oder füllen Platzhalter aus. Vier Seiten mit Musterlösungen für Übung oder Wiederholung an Realschule, Gesamtschule und Oberschule.",
 alt="Arbeitsblatt Terme ausmultiplizieren für Mathe Klasse 7 bis 9 mit Expertenaufgaben und Lösung"),
dict(img="linfkt1_b_nutzen.jpg",id="1967053",board="mathe_e",t="2026-12-16T12:41:00+01:00",
 titel="Lineare Funktionen wiederholen: Arbeitsblatt Mathe mit Lösung",
 text="Lineare Funktionen wiederholen: Arbeitsblatt Mathe mit Lösung. Die Schülerinnen und Schüler stellen Funktionsgleichungen zu Sachsituationen auf, berechnen fehlende Koordinaten, machen die Punktprobe, ergänzen Wertetabellen und lesen Steigung und y-Achsenabschnitt am Schaubild ab. Sieben Seiten mit sechs Aufgaben und ausführlichen Lösungen für Übung oder Wiederholung an Realschule, Gesamtschule und Oberschule.",
 alt="Arbeitsblatt Lineare Funktionen wiederholen für Mathe mit Funktionsgleichung, Punktprobe und Lösung"),
dict(img="spiegelbild_a_mockup.jpg",id="1927498",board="phys_e",t="2026-12-16T15:19:00+01:00",
 titel="Spiegelbild: Arbeitsblatt Physik Optik mit Lösung",
 text="Spiegelbild: Arbeitsblatt Physik Optik mit Lösung. Die Schülerinnen und Schüler lesen einen Text über Reflexion, nennen die Regel für die Lage des Spiegelbilds, erklären, warum ein Spiegelbild ein Trugbild ist, und konstruieren das Spiegelbild eines Turms mit Lichtstrahlen. Vier Seiten mit sechs Fragen und Musterlösung, geeignet für Einführung oder Übung in der Sekundarstufe I.",
 alt="Arbeitsblatt Spiegelbild für Physik Optik mit Konstruktionsaufgabe und Lösung"),
dict(img="ki_alltag_b_nutzen.jpg",id="1905034",board="digi_g",t="2026-12-16T18:03:00+01:00",
 titel="KI im Alltag verstehen: Arbeitsblatt Informatik Medienbildung mit Lösung",
 text="KI im Alltag verstehen: Arbeitsblatt Informatik Medienbildung mit Lösung. Die Schülerinnen und Schüler ordnen acht Alltagssituationen zu, ob Künstliche Intelligenz im Spiel ist, ergänzen einen Lückentext mit Wortbox und beurteilen am Beispiel TikTok, wie Empfehlungen entstehen und wer davon profitiert. Fünf Seiten mit Musterlösung für Einführung oder Übung in der Sekundarstufe I.",
 alt="Arbeitsblatt KI im Alltag verstehen für Informatik und Medienbildung mit Lösung"),
dict(img="linfkt_paket_c_einblick.jpg",id="1971836",board="mathe_g",t="2026-12-17T07:57:00+01:00",
 titel="Lineare Funktionen: Materialpaket Mathe Wiederholung mit Lösungen",
 text="Lineare Funktionen: Materialpaket Mathe zur Wiederholung, mit Lösungen. Teil I und Teil II lassen die Schülerinnen und Schüler Funktionsgleichungen aufstellen, Punkte prüfen, Wertetabellen ergänzen, Geraden zeichnen und parallele und senkrechte Geraden bestimmen. Zwei Materialien mit zusammen 14 Seiten inklusive Lösungen für Wiederholung oder Vertretung an Realschule, Gesamtschule und Oberschule.",
 alt="Materialpaket Lineare Funktionen für Mathe mit zwei Wiederholungsblättern und Lösungen"),
dict(img="weisses_licht_b_nutzen.jpg",id="2082193",board="nawi_g",t="2026-12-17T10:44:00+01:00",
 titel="Zerlegung des weißen Lichts: Arbeitsblatt Physik Optik mit Lösung",
 text="Zerlegung des weißen Lichts: Arbeitsblatt Physik Optik mit Lösung. Die Schülerinnen und Schüler lesen einen Text zum Prisma, nennen die Farben des Spektrums in der richtigen Reihenfolge und erklären, warum Rot und Violett unterschiedlich stark gebrochen werden. Sechs Fragen auf drei Seiten mit Musterlösung, geeignet für Einführung oder Übung in der Sekundarstufe I.",
 alt="Arbeitsblatt Zerlegung des weißen Lichts für Physik Optik mit Prisma und Lösung"),
dict(img="gewinde_b_nutzen.jpg",id="1732322",board="tech_e",t="2026-12-17T13:16:00+01:00",
 titel="Kernlochdurchmesser berechnen: Arbeitsblatt Technik Gewindeschneiden mit Lösung",
 text="Kernlochdurchmesser berechnen: Arbeitsblatt Technik Gewindeschneiden mit Lösung. Die Schülerinnen und Schüler erklären Nenndurchmesser und Steigung, nennen die Formel für das Kernloch und berechnen es für M10 und M5. Ein zweiter Text zum maschinellen Gewindeschneiden kommt mit Fragen dazu. Vier Seiten mit Lösungen für Unterricht oder Vertretung an Realschule, Gesamtschule und Oberschule.",
 alt="Arbeitsblatt Kernlochdurchmesser berechnen für Technik Gewindeschneiden mit Lösung"),
dict(img="klammern_a_mockup.jpg",id="2010726",board="mathe_g",t="2026-12-17T16:31:00+01:00",
 titel="Terme mit Plus- und Minusklammer: Arbeitsblatt Mathe Klasse 7 bis 9 mit Lösung",
 text="Terme mit Plus- und Minusklammer: Arbeitsblatt Mathe Klasse 7 bis 9 zur Übung, mit Lösung. Die Schülerinnen und Schüler lösen Plusklammern und Minusklammern auf, drehen dabei die Vorzeichen richtig um und fassen gleichartige Glieder zusammen. In den Expertenaufgaben ergänzen sie Lücken und korrigieren Fehler. Vier Seiten mit Lösungen für Übung oder Wiederholung an Realschule, Gesamtschule und Oberschule.",
 alt="Arbeitsblatt Terme mit Plus- und Minusklammer für Mathe Klasse 7 bis 9 mit Expertenaufgaben und Lösung"),
dict(img="mauerverbaende_c_einblick.jpg",id="1758651",board="tech_e",t="2026-12-17T19:12:00+01:00",
 titel="Mauerverbände: Arbeitsblatt Technik Bautechnik mit Lösung",
 text="Mauerverbände: Arbeitsblatt Technik Bautechnik mit Lösung. Die Schülerinnen und Schüler unterscheiden Läuferverband und Binderverband, lernen Lagerfugen und Stoßfugen kennen, ordnen fehlerhaften Mauern die verletzte Mauerregel zu und färben im Grundriss tragende, aussteifende und nichttragende Wände. Sechs Seiten mit Ausschneideteil und Lösung für Einführung oder Übung an Realschule, Gesamtschule und Oberschule.",
 alt="Arbeitsblatt Mauerverbände für Technik Bautechnik mit Läuferverband, Binderverband und Lösung"),
]
# Texte prüfen
used=set(json.load(open('/tmp/times.json')))
ok=True; days={}
for p in P:
    n=len(p['text']); 
    errs=[]
    if len(p['titel'])>100 or 'Lösung' not in p['titel']: errs.append('titel')
    if not 300<=n<=450: errs.append(f'text {n}')
    if '#' in p['text'] or re.search('[–—]',p['titel']+p['text']+p['alt']): errs.append('zeichen')
    if p['alt'].startswith('Pin:') or 'Lösung' not in p['alt']: errs.append('alt')
    hm=p['t'][11:16]
    if hm in used or hm[3:] in ('00','15','30','45'): errs.append('zeit '+hm)
    used.add(hm); days.setdefault(p['t'][:10],[]).append(hm)
    print(p['img'],len(p['titel']),n,errs or 'ok'); ok&=not errs
for d,l in days.items():
    mins=[int(x[:2])*60+int(x[3:]) for x in l]
    print(d,l,'min Abstand',min(b-a for a,b in zip(mins,mins[1:])), 'Start',l[0],'Ende',l[-1])
print('ALLES OK' if ok else 'FEHLER')
json.dump(P,open('plan.json','w'),ensure_ascii=False,indent=1)
