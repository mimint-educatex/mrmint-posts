# Reel mit Stimme: Werkzeugkasten (Stand 31.12.2026)

Ablauf siehe Skill `mrmint-reel-stimme`.

## Aktueller Weg
- `stimme.py`: `schneide(media, [(folie, wortzahl), ...])` lädt eine am Stück erzeugte Aufnahme, schneidet sie in Folien (`audio_neu/sN.wav`, `worte.json`) und gleicht die Lautheit an. Nie beschleunigen.
- `basis.py`: Zeichenbausteine und `film(...)`. Ein neues Video braucht nur `film.py`, `audio_neu/` und `STATUS.md`. `python3 film.py stills x.png` (Kontaktbogen), `python3 film.py` (reel.mp4 und cover.png), `bilder(F, [(0, 1.2), ...])` für einzelne Zeitpunkte.
- `umbau.py`: Motor dahinter (Bild, Untertitel, Mischung).
- `PRUEFAUFTRAG.md`: Text für den Prüfagenten.
- `MUSIK.md`: Beat holen und Lizenz. `sfx/`: CC0-Geräusche, Herkunft in `sfx/LIZENZEN.md`.
- Beispiele: `2026-12-lehrprobe-sinnvoll/film.py`, `2026-12-textaufgaben-lesen/film.py`, `2026-12-selbstkontrolle-ki/film.py`.

## Alt, nur als Fundgrube
`anim.py`, `words.py`, `chrome.py`, `mux.py`, `musik.wav` (alter Stil mit gestreckter Stimme und Flächenmusik).
