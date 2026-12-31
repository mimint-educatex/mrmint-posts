# Reel mit Stimme: Werkzeugkasten (Stand 31.12.2026)

**Diese Regeln sind neuer als der Skill `mrmint-reel-stimme` mit Stand 16.12.2026 und gehen ihm vor.** Vor allem: Stimme nicht mehr mit atempo 1.08 beschleunigen, eine Aufnahme am Stück statt Satz für Satz, `film.py` mit `basis.py` statt `anim.py`, Prüfagent ist Pflicht.

## Aktueller Weg
- `stimme.py`: `schneide(media, [(folie, wortzahl), ...])` lädt eine am Stück erzeugte Aufnahme, schneidet sie in Folien (`audio_neu/sN.wav`, `worte.json`) und gleicht die Lautheit an. Nie beschleunigen.
- `basis.py`: Zeichenbausteine und `film(...)`. Ein neues Video braucht nur `film.py`, `audio_neu/` und `STATUS.md`. `python3 film.py stills x.png` (Kontaktbogen), `python3 film.py` (reel.mp4 und cover.png), `bilder(F, [(0, 1.2), ...])` für einzelne Zeitpunkte.
- `umbau.py`: Motor dahinter (Bild, Untertitel, Mischung).
- `PRUEFAUFTRAG.md`: Text für den Prüfagenten.
- `MUSIK.md`: Beat holen und Lizenz. `sfx/`: CC0-Geräusche, Herkunft in `sfx/LIZENZEN.md`.
- Beispiele: `2026-12-lehrprobe-sinnvoll/film.py`, `2026-12-textaufgaben-lesen/film.py`, `2026-12-selbstkontrolle-ki/film.py`.

## Alt, nur als Fundgrube
`anim.py`, `words.py`, `chrome.py`, `mux.py`, `musik.wav` (alter Stil mit gestreckter Stimme und Flächenmusik).

# Regeln

## 1. Feste Absprachen

- Infoposts als Kurzvideo aus Davides eigener Erfahrung, Stimme "Sample1", gezeichnete Szenen, große Untertitel, wenig Text. Instagram und TikTok bekommen DASSELBE Video.
- Videos werden vorproduziert. Gepostet oder in Buffer eingeplant wird NUR nach Davides ausdrücklichem Wort.
- Nie Erfahrungen erfinden. Ich-Aussagen nur, wenn er sie gesagt hat, mit Datum der Quelle in STATUS.md. Auch Halbsätze prüfen ("und ich habe Zeit für ..." war erfunden und musste raus). Beispiele im Bild, die nicht von ihm stammen, in STATUS.md als offen führen und ihm nennen.
- Keine schon geposteten Themen, keine heiklen Rechtsthemen, keine Lehrerklischees, keine Schüler- oder Schulnamen, eduki im Video nicht nennen. Zahlen nur mit Beleg oder als seine Erfahrung.
- Keine Gedankenstriche, nirgends. Deutsch, kurz, Ergebnis zuerst.
- Fotos und Stockclips sind verworfen: gezeichnet bleibt gezeichnet. Kein Gesicht, mintgrünes Layout.

## 2. Inhalt und Skript

- 17 bis 28 Sekunden, EIN Thema, 4 bis 6 Folien, eine Folie = ein Satz. Zweites Thema wird ein eigenes Video.
- Aufbau: Hook, erster Nutzen spätestens auf Folie 2, Einschränkung ehrlich nennen, Schlussfrage.
- Hook: Zahl, Widerspruch oder Szene, die Lehrkräfte sofort kennen ("Bis zu zwanzig Stunden Vorbereitung, für EINE Unterrichtsstunde", "Ich gebe meinen Schülern die Lösungen"). Das große Thema muss vorkommen. Vorgegebene Hooks wörtlich.
- Mindestens ein echtes Detail von Davide früh im Video (Kästchen millimetergenau ausgerichtet). Das hebt Hook und Viralpotenzial am meisten.
- Schlussfrage, über die man streiten oder von der man erzählen kann ("Buch, oder alles selbst gemacht?"), nicht "Was denkst du?".
- Gesprochen nie "Ref", immer Referendariat oder Vorbereitungsdienst. Nach dem Umstellen von Sätzen alle Bezüge prüfen (er, ihn, das).
- Skript zeigen, erst nach seinem Okay die Stimme erzeugen, außer er hat den Auftrag schon komplett gegeben.

## 3. Stimme (ElevenLabs)

- Davide klingt aktiv und lebendig. EINE Aufnahme für das ganze Skript, nicht Satz für Satz: `creative_generate_speech`, model `eleven_v4`, Stimme "Sample1", generations_count 1, stability 0.35 bis 0.45.
- Tags sparsam: `[lively]` am Anfang, `[curious]` vor der Schlussfrage. Pro Video höchstens zwei, drei Wörter in GROSSBUCHSTABEN. Nicht "!" plus Großbuchstaben plus stability 0.3 bei kurzen Einzelsätzen, dann springt die Tonhöhe.
- NIE beschleunigen, strecken, höher machen oder mit EQ bearbeiten (kein atempo, kein rubberband). Das klang für Davide "gepitcht" und "metallisch". Zu lang heißt: Text kürzen.
- Aufrufe nie wiederholen, jeder kostet. Mehrere Aufnahmen laufen teils nacheinander, einfach mit `creative_get_flow_run_status` weiter abfragen. Kosten ab 1.1.2027 rund 1 Credit pro Zeichen (vorher halb), Reset um den 13. des Monats, Stand mit `account_get_usage`.
- Schneiden: `from stimme import schneide; schneide(media, [(1, 9), (2, 11), ...])` im Videoordner. Danach am Ende jeder Folie prüfen, ob ein t, k oder p fehlt (einmal passiert bei "selbst"). Muss ein Halbsatz raus, geht das mit `weg=[(von, bis)]` an Folienrändern.

## 4. Musik, Mischung, Geräusche

- `musik_beat.mp3` (Lo-Fi, 99 BPM), sehr leise (0.042), Schlussfrage OHNE Musik. Keine Flächenmusik (Fahrstuhl), kein Heavy Metal.
- `film()` in basis.py setzt das schon: sanfter Kompressor, Ziel rund -16,5 LUFS, Spitze unter -1 dBFS.
- Höchstens 2 bis 3 leise Geräusche pro Video, nur aus `sfx/` (CC0, Liste in LIZENZEN.md). Aus der Remotion-Sammlung sind "ding", "record-scratch" und "spongebob-fail" NICHT frei.

## 5. Bild: eine durchgehende Geschichte

- Dieselben Figuren vom ersten bis zum letzten Bild (Lehrkraft in Mint, Kinder und Eltern in festen Farben) an einem Ort mit Boden, Tisch und Tafel. Am besten zieht sich ein einziges Beispiel durch (Lena und die Äpfel).
- Bausteine aus `basis.py`: `titel`, `tafel`, `gesicht` (froh, neutral, muede, sorge, oh, blinzelt selbst), `sprech`, `pille`, `plakette`, `blatt`, `buch`, `stift`, `tisch`, `dreh` (gedrehte Schrift), `fest` (Schrift setzen, damit der Stift davor liegt), `T(folie, wort)`, `an(zeit)`.
- Erste und letzte Folie dunkelgrün, dazwischen helles Mint. Titel steht ab Bild 0. Seine letzte Zeile darf die Antwort zurückhalten und erst beim gesprochenen Wort umspringen ("Wirklich jedes?" wird "Muss es nicht!").
- Jede Bewegung hängt am Wort. Etwa jede Sekunde ändert sich etwas Sichtbares, nie länger als 1,5 s nur Wippen. Kritisch sind Sekunde 1 bis 4. Listen und Zettel beim Sprechen Punkt für Punkt füllen, Sätze in Blasen erst zeigen, wenn sie gesprochen werden.
- Ohne Ton verständlich: Überschrift und Zeichen müssen zusammen eindeutig sein (Frage "Woran hakt es?" mit rotem X an der richtigen Antwort war das Gegenteil).
- Zeichenbereich y 150 bis 1165 im Bild von `film.py`, Untertitel darunter, ganz unten frei für die App. Schrift höchstens 985 px breit.

Häufige Fehler, die die Prüfer gefunden haben:
- Figuren schweben über Boden oder Tisch, Unterkante schaut unter dem Tisch hervor (Figur mit s: Fuß liegt bei cy + 0,55 s).
- Gegenstände fliegen durch die Überschrift, über Gesichter oder hinter eine Pille.
- Stift liegt unter der Schrift oder ragt unten aus dem Zeichenbereich.
- Karten verlieren beim Drehen ihre Schrift, Pille und Sprechblase überlagern sich kurz, Zipfel zeigt auf eine andere Blase.
- Pillen ohne Rand, unvollständige Behördennamen, unpassende Beispiele (Gleichung beim KI-Detektor).
- Untertitel zerreißt Satzteile ("nach. Wie bist du"): Gruppen in `unter` von Hand setzen.

## 6. Bauen und prüfen

1. `python3 film.py stills x.png`, Kontaktbogen ansehen, dazu mit `bilder()` die Übergänge und Zwischenzeiten. Erst dann `python3 film.py`. Höchstens zwei Renderings gleichzeitig.
2. STATUS.md: Stand, Dauer, Skript, Herkunft der Aussagen mit Datum, offene Punkte, Captions, Quellen.
3. PFLICHT: Über JEDES Video läuft ein eigener Prüfagent, der den Bau nicht kennt. Auftrag: `tools/reel_stimme/PRUEFAUFTRAG.md` plus Ordner und Runde. Er sieht Bilder im Halbsekundentakt an, misst den Ton und vergibt Noten für Hook, Inhalt, Optik, Tempo, Ton, Viralpotenzial.
4. Muss-Punkte beheben, sinnvolle Kann-Punkte gleich mit, neu rendern, DENSELBEN Agenten erneut prüfen lassen. Wiederholen, bis GO kommt und möglichst jede Note mindestens 6 von 10 ist. Bleibt eine Note darunter, Davide den Grund nennen statt die Note zu schönen.
5. Agent-Aussagen über Sachen, die er nicht wissen kann (Bestätigung durch Davide), selbst prüfen. Niemand kann den Ton hören: ehrlich sagen und Davide um sein Ohr bitten.
6. Commit, `git pull --rebase`, Push. Video per SendUserFile schicken. `stumm.mp4` und `musik_beat.mp3` nicht einchecken.

## 7. Captions und Buffer (nur nach Davides Wort)

- TikTok: lange Caption mit Zusatzinfos und 5 Hashtags, `metadata.tiktok.title`. Instagram: kurz mit 8 Hashtags. Beide enden mit der echten Frage und "Stimme und Musik im Video sind mit KI erzeugt."
- Instagram `type: reel`, `shouldShareToFeed: true`, kein firstComment. TikTok dasselbe Video.
- Datei zuerst mit `upload_asset` (raw-Link mit Commit-SHA, vorher HTTP 200) in Buffer laden, die Asset-ID gilt für beide Kanäle. Vorschaubild über `metadata.thumbnailOffset` in Millisekunden: der Moment, in dem Titel und Auflösung zusammen zu sehen sind.
- Vorher `list_posts`: höchstens 10 geplante Posts pro Kanal, kein zweiter am selben Tag, Materialposts nicht verdrängen. Uhrzeit bisher 18:00 werktags, 10:00 samstags. Termin passend zum Thema (Elternabend kurz vor den Elternabenden).
- Die Instagram-Story zählt im Limit mit. Passt sie nicht hinein, Davide sagen. TikTok-Story macht er selbst.
- Veröffentlichte Posts nie löschen und neu hochladen. Eingeplante lassen sich noch tauschen.
