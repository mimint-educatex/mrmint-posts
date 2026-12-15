# Reel mit Stimme: Werkzeugkasten (Stand 16.12.2026)

Ablauf siehe Skill `mrmint-reel-stimme`. Dateien hier:
- `anim.py`: Renderer (1080x1920, 30 fps). Szenen `s1..sN` zeichnen mit cv2/PIL, `TA` = lokale Zeit, `T(i, wort)` = Startzeit eines Wortes. Hilfsfunktionen fuer Personen, Sprechblasen, Haken, Sanduhr, Lupe, Tasten, Ballons, Spiegel, Bausteine sind enthalten und koennen kopiert werden. Zoom ueber `PATH = {folie: [(ta, scale, fx, fy), ...]}`. `python3 anim.py stills` = Standbilder in `stills/`, `python3 anim.py` = `stumm.mp4`.
- `words.py`: Wort-Zeitstempel pro Folie als Text `Wort start ende|Wort start ende` (Rohzeiten aus ElevenLabs, NICHT durch 1.08 geteilt) und `chunks()` fuer die Untertitel.
- `chrome.py`: erzeugt `chrome/c_i.png` (Kicker, Seitenzahl, Logo, @mrmint18). Kicker-Liste `K` anpassen.
- `mux.py`: Stimmen + Musik + Video zu `reel.mp4`.
- `musik.wav`: ruhiger lokaler Loop (Lautstaerke 0.09 im Mux).

Neues Video: Ordner `2026-12-<thema>/` anlegen, `anim.py words.py chrome.py` hineinkopieren, `aud.txt` (Liste der Sekunden), `audio/` (Roh-MP3 sN.mp3), `audio_f/` (ffmpeg -filter:a atempo=1.08) anlegen. `anim.py` und `chrome.py` muessen im Videoordner liegen (sie finden `mrmint_mint2` ueber `../tools`, der Ordner liegt daher direkt im Repo-Root). In `anim.py` die Szenen (`s2`..`s7`), `SCENES`, `PATH`, `dark` und die Standbild-Zeiten `pts` anpassen. Beispiel fuer ein fertiges Video: `2026-12-perfektionismus-zeitfresser/`.
