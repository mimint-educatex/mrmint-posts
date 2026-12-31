---
name: "mrmint-reel-stimme"
description: "MrMint Info-Reels mit Davides geklonter Stimme (ElevenLabs), gezeichneten Szenen und Untertiteln, vorproduziert im Repo. Bei Video-Post, Reel mit Stimme, Referendariat-Tipps als Video."
---

# MrMint Reel mit Stimme (Stand 31.12.2026)

Ergänzt `mrmint-instagram-post` (Repo-Setup, Buffer, Captions, Story, Posting-Regeln stehen dort). Dieses Skill beschreibt NUR, wie ein Stimmen-Video entsteht, damit es beim Satz "Mach ein Video zu Thema X" sofort klappt. Nicht für Material-Posts (Material-Look) und nicht für Erklärvideos auf dem Surface (Skill `erklaervideo`).

## 0. Kaltstart (immer zuerst, ohne Rückfragen)

1. Repo `mimint-educatex/mrmint-posts` mit `add_repo` (push) anhängen, nach `/home/claude/mrmint-posts` klonen (Details im Skill `mrmint-instagram-post`).
2. `tools/reel_stimme/README.md` lesen, dann `basis.py` und ein Beispiel (`2026-12-lehrprobe-sinnvoll/film.py`). Der alte Weg (`anim.py`, `words.py`, `chrome.py`, `mux.py`) ist nur noch Fundgrube.
3. Beat holen (liegt nicht im öffentlichen Repo): Anleitung in `tools/reel_stimme/MUSIK.md`, kostenlos, nicht neu erzeugen.
4. Memory `/areas/mrmint-instagram.md` lesen: Davides echte Erfahrungen und schon gepostete Themen. `OFFENE-PUNKTE-REELS.md` im Repo lesen.
5. Neuer Ordner `JJJJ-MM-<thema>/` im Repo-Root. Pakete: `pip install opencv-python-headless pillow numpy --break-system-packages`, falls nötig.

## 1. Feste Absprachen

- Infoposts als Kurzvideo aus Davides eigener Erfahrung, Stimme "Sample1", gezeichnete Szenen, große Untertitel, wenig Text. Instagram und TikTok bekommen DASSELBE Video.
- Videos werden vorproduziert. Gepostet oder in Buffer eingeplant wird NUR nach Davides ausdrücklichem Wort.
- Nie Erfahrungen erfinden. Ich-Aussagen nur, wenn er sie gesagt hat, mit Datum der Quelle in STATUS.md. Auch Halbsätze prüfen ("und ich habe Zeit für ..." war erfunden und musste raus). Beispiele im Bild, die nicht von ihm stammen, in STATUS.md als offen führen und ihm nennen.
- Keine schon geposteten Themen, keine heiklen Rechtsthemen, keine Lehrerklischees, keine Schüler- oder Schulnamen, eduki im Video nicht nennen. Zahlen nur mit Beleg oder als seine Erfahrung.
- Keine Gedankenstriche, nirgends. Deutsch, kurz, Ergebnis zuerst.
- Fotos und Stockclips sind verworfen: gezeichnet bleibt gezeichnet. Kein Gesicht, mintgrünes Layout.

## 2. Inhalt und Skript

ZUERST DER INHALT (Davide hat am 31.12.2026 zwei Videos verworfen, weil beim Kürzen ungefragt das Wichtigste weggefallen war):
- Vor dem Schreiben zwei Sätze notieren: Was will der Zuschauer nach diesem Titel wissen? WARUM ist das so, was hat er davon? Beide Antworten müssen im Video stehen und dürfen nie gekürzt werden. "So mache ich es" ohne Nutzen ist kein Inhalt.
- Alle Aussagen von Davide zum Thema auflisten und nach Wichtigkeit ordnen. Eine Nebensache darf nicht zur Hauptsache werden, nur weil sie ein schönes Bild gibt (Kästchen am Arbeitsblatt statt Ziel, Aufbau und Methoden).
- Was gestrichen wird, in STATUS.md unter "Gestrichen" mit Grund notieren und Davide beim Zeigen des Skripts in einem Satz nennen. Nie still weglassen.
- Vorteile vor Einschränkungen: erst Problem, dann Nutzen, dann der Haken.
- Auch Bilder, Titelbild und beide Captions müssen die Hauptaussage tragen.

- 17 bis 28 Sekunden, EIN Thema, 4 bis 6 Folien, eine Folie = ein Satz. Zweites Thema wird ein eigenes Video.
- Aufbau: Hook, erster Nutzen spätestens auf Folie 2, Einschränkung ehrlich nennen, Schlussfrage.
- Hook: Zahl, Widerspruch oder Szene, die Lehrkräfte sofort kennen ("Bis zu zwanzig Stunden Vorbereitung, für EINE Unterrichtsstunde", "Ich gebe meinen Schülern die Lösungen"). Das große Thema muss vorkommen. Vorgegebene Hooks wörtlich.
- Mindestens ein echtes Detail von Davide früh im Video (Kästchen millimetergenau ausgerichtet). Das hebt Hook und Viralpotenzial am meisten.
- Schlussfrage, über die man streiten oder von der man erzählen kann ("Buch, oder alles selbst gemacht?"), nicht "Was denkst du?".
- Gesprochen nie "Ref", immer Referendariat oder Vorbereitungsdienst. Nach dem Umstellen von Sätzen alle Bezüge prüfen (er, ihn, das).
- Skript zeigen, erst nach seinem Okay die Stimme erzeugen, außer er hat den Auftrag schon komplett gegeben.

## 3. Stimme (ElevenLabs)

- Die Stimmung richtet sich nach dem THEMA. Die lebendige Sprechweise ist NICHT Pflicht. Vor dem Erzeugen eine Stimmung wählen und Davide zusammen mit dem Skript in einem Satz sagen, welche und warum:

| Stimmung | Passt zu | Einstellung | Musik, Bild |
|---|---|---|---|
| Lebendig | Alltag, Tipps, Humor, zugespitzte Hooks | `[lively]` am Anfang, `[curious]` vor der Schlussfrage, stability 0.35 bis 0.45 | Beat 0.042, bewegte Szenen |
| Sachlich | Fakten, Regeln, Erklärungen, Abwägen | keine aufgeregten Tags, höchstens `[curious]` am Ende, stability um 0.5 | Beat leiser oder gleich, kaum Geräusche |
| Ernst | Belastung, Überforderung, Mobbing, Konflikte, Trauer, Krankheit | keine Tags, keine Großbuchstaben, kein "!", kurze ruhige Sätze, Pausen stehen lassen, stability 0.5 bis 0.6 | ohne Musik (`musik=0.0`), keine Geräusche, wenig Bewegung, keine Witze und keine Dauerlächler, stille Schlussfrage |

- Nur "Lebendig" ist erprobt (sechs Videos, 31.12.2026). Die Werte für Sachlich und Ernst sind Startwerte: beim ersten Video dieser Art Davide die Aufnahme VOR dem Bau anhören lassen. Ruhig heißt nicht einschläfernd: Die alte ruhige Fassung war ihm zu langsam.
- Mischt ein Video beides, entscheidet das Thema, nicht der Hook. Im Zweifel eine Stufe ruhiger. Sagt Davide eine Stimmung, gilt die.
- EINE Aufnahme für das ganze Skript, nicht Satz für Satz: `creative_generate_speech`, model `eleven_v4`, generations_count 1. Die voice_id von "Sample1" (Davides geklonte Stimme) mit `voices_list_mine` holen.
- Pro Video höchstens zwei, drei Wörter in GROSSBUCHSTABEN, nur bei Lebendig. Nicht "!" plus Großbuchstaben plus stability 0.3 bei kurzen Einzelsätzen, dann springt die Tonhöhe.
- NIE beschleunigen, strecken, höher machen oder mit EQ bearbeiten (kein atempo, kein rubberband). Das klang für Davide "gepitcht" und "metallisch". Zu lang heißt: Text kürzen.
- Aufrufe nie wiederholen, jeder kostet. Mehrere Aufnahmen laufen teils nacheinander, einfach mit `creative_get_flow_run_status` weiter abfragen. Kosten ab 1.1.2027 rund 1 Credit pro Zeichen (vorher halb), Reset um den 13. des Monats, Stand mit `account_get_usage`.
- Schneiden: `from stimme import schneide; schneide(media, [(1, 9), (2, 11), ...])` im Videoordner. Danach am Ende jeder Folie prüfen, ob ein t, k oder p fehlt (einmal passiert bei "selbst"). Muss ein Halbsatz raus, geht das mit `weg=[(von, bis)]` an Folienrändern.

## 4. Musik, Mischung, Geräusche

- Standard bei Lebendig: `musik_beat.mp3` (Lo-Fi, 99 BPM), sehr leise (0.042), Schlussfrage OHNE Musik. Bei ernsten Themen keine Musik (siehe Abschnitt 3). Keine Flächenmusik (Fahrstuhl), kein Heavy Metal.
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
3. PFLICHT, zwei Stufen. Vor der Aufnahme prüft ein Agent das SKRIPT gegen Davides Aussagen und die Liste der gestrichenen Sätze (das spart Credits). Danach läuft über JEDES Video ein eigener Prüfagent, der den Bau nicht kennt. Auftrag: `tools/reel_stimme/PRUEFAUFTRAG.md` plus Ordner, Runde, Davides Aussagen im Wortlaut und die gestrichenen Sätze. Ohne diese beiden Listen kann er den Inhalt nicht beurteilen. Er sieht Bilder im Halbsekundentakt an, misst den Ton und prüft, ob Stimmung, Musik und Figuren zum Thema passen, und vergibt Noten für Hook, Inhalt, Optik, Tempo, Ton, Viralpotenzial.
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

## 8. Aus den Zahlen lernen

- Am besten liefen bisher Beiträge mit persönlicher Lehrprobe-Erfahrung. Entscheidend ist die erste Szene, die Länge allein erklärt die Aufrufe nicht.
- Noten der Prüfagenten sind Einschätzungen, keine Vorhersage. Nach einigen Videos die echten Zahlen aus Buffer mit den Noten vergleichen und diese Regeln anpassen.

## 9. Davides Rückmeldungen, die schon eingeflossen sind

- Hooks zielgerichtet, seine eigenen Beobachtungen vor allgemeinen Tipps.
- Stimme nicht einschläfernd und ohne künstliches Tempo, aber passend zum Thema: Bei einem ernsten Thema passt keine aufgeregte Stimme.
- Musik passend zum Informativen, keine Fahrstuhlmusik.
- Animationen abwechslungsreich und passend zur Aussage, nicht KI-artig wiederholt. Smileys statt Herzen, schlichte Figuren.
- Lösungen-Video: Vorteile gegenüber dem Plenum fehlten, "Sinn komplett verfehlt". Lehrprobe-Video: nur Arbeitsblätter und Perfektionismus, "das Unwichtigste".
- Reflektiert statt schwarz oder weiß.
