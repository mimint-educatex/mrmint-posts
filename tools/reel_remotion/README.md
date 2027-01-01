# Reel mit Remotion: Standardweg ab 1.1.2027

Regeln für Inhalt, Stimme und Effekte: `skills/mrmint-reel-stimme/SKILL.md`. Beispiel: `2026-12-elternabend-kurz/film.tsx`.

## Ablauf
1. Stimme schneiden wie bisher: `tools/reel_stimme/stimme.py` (erzeugt `audio_neu/`).
2. Beat holen (`tools/reel_stimme/MUSIK.md`), dann im Videoordner `ton_bauen.py` anlegen (Vorlage: Elternabend) und `python3 ton_bauen.py` starten. Ergebnis: `ton.m4a`.
3. `film.tsx` im Videoordner schreiben: Importe aus `./basis`, `lade(worte)` zuerst, eine Komponente je Folie, am Ende `export default reel({...})`.
4. Vom Repo-Root aus: `bash tools/reel_remotion/bauen.sh <ordner> bild 3.6 bild.png` für einzelne Bilder, `bash tools/reel_remotion/bauen.sh <ordner>` für `reel.mp4`. Der erste Lauf installiert alles.

## Bausteine in src/basis.tsx
- Zeit: `T(folie, "Wort")` ist der Zeitpunkt des gesprochenen Worts, `t` die Sekunden in der Folie. `sp(t, ab)` federt von 0 auf 1, `lin(t, a, b)` läuft gleichmäßig.
- Zeichnen: `Figur`, `Blase`, `Uhr`, `Klapp` (Klappuhr), `Zug` (Strich zeichnet sich selbst), `Pop`, `Worte`, `Svg`, `Box`, `txt`.
- `reel({szenen, gruppen, schluessel, hell, zoom})`: Untertitel, gelbe Schlüsselwörter, Logo, Übergänge und Ton. Falsche Wortzahl in `gruppen` bricht mit Meldung ab.
- Fläche: 1080 x 1920. Titel ab y 205, auf Folie 1 ab 305 (sonst in der Profilkachel abgeschnitten). Szene bis y 1212, Untertitel ab 1279, unter 1540 frei lassen.
- Räumliche Tiefe über CSS (`perspective`, `rotateY`). Das reicht, schweres 3D mit WebGL ist nicht nötig.

Nicht einchecken: `node_modules/`, `public/`, `src/film.tsx`, `src/worte.json`, `musik_beat.mp3`. Remotion ist für Einzelpersonen und Teams bis drei Leute kostenlos, auch gewerblich.
