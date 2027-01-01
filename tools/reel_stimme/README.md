# Reel mit Stimme: Werkzeugkasten (Stand 31.12.2026)

**Regeln: `skills/mrmint-reel-stimme/SKILL.md` in diesem Repo lesen. Diese Fassung ist neuer als ein Skill mit Stand 16.12.2026 und geht ihm vor.** Vor allem: Stimmung der Stimme nach dem Thema wählen (lebendig ist nicht Pflicht, bei ernsten Themen ruhig), nie mit atempo beschleunigen, eine Aufnahme am Stück, `film.py` mit `basis.py` statt `anim.py`, Prüfagent ist Pflicht.

**Ab 1.1.2027 entsteht das Bild mit Remotion: `tools/reel_remotion/README.md`.** Von hier bleiben Stimme (`stimme.py`), Mischung, Beat und Geräusche in Gebrauch. `film.py` mit `basis.py` ist die Reserve.

## Python-Weg
- `stimme.py`: `schneide(media, [(folie, wortzahl), ...])` lädt eine am Stück erzeugte Aufnahme, schneidet sie in Folien (`audio_neu/sN.wav`, `worte.json`) und gleicht die Lautheit an. Nie beschleunigen.
- `basis.py`: Zeichenbausteine und `film(...)`. Ein neues Video braucht nur `film.py`, `audio_neu/` und `STATUS.md`. `python3 film.py stills x.png` (Kontaktbogen), `python3 film.py` (reel.mp4 und cover.png), `bilder(F, [(0, 1.2), ...])` für einzelne Zeitpunkte.
- `umbau.py`: Motor dahinter (Bild, Untertitel, Mischung).
- `PRUEFAUFTRAG.md`: Text für den Prüfagenten.
- `MUSIK.md`: Beat holen und Lizenz. `sfx/`: CC0-Geräusche, Herkunft in `sfx/LIZENZEN.md`.
- Beispiele: `2026-12-lehrprobe-sinnvoll/film.py`, `2026-12-textaufgaben-lesen/film.py`, `2026-12-selbstkontrolle-ki/film.py`.

## Alt, nur als Fundgrube
`anim.py`, `words.py`, `chrome.py`, `mux.py`, `musik.wav` (alter Stil mit gestreckter Stimme und Flächenmusik).
