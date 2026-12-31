# Musik für die Stimm-Videos

- `musik.wav`: alter Flächenklang ohne Rhythmus. Wirkt wie Fahrstuhlmusik, für neue Videos nicht mehr nehmen.
- `musik_beat.mp3`: Lo-Fi-Beat, rund 99 BPM, 60 s, ohne Gesang, am 31.12.2026 mit ElevenLabs Music erzeugt (450 Credits).
  - Liegt bewusst nicht im Repo, weil das Repo öffentlich ist.
  - Kostenlos neu holen, NICHT neu erzeugen: `creative_get_flow_run_status` mit flow_id `i6y8SXgkxmhisMSW7DRb` und session_id `zQl3gvY8IQ2z3lq4k8dS`, Datei per curl als `tools/reel_stimme/musik_beat.mp3` speichern.
  - Lizenz (Starter, geprüft am 31.12.2026): Online-Nutzung auch kommerziell erlaubt, keine Namensnennung. Verboten sind Film, TV, Radio, Musik-Streaming und das Anbieten als Musikbibliothek. Quelle: https://elevenlabs.io/eleven-music-model-specific-terms

Mischung: `musik=0.042`, `sanft=True`, `musikende=<Folie der Schlussfrage>`. Stimme nie mit atempo oder rubberband beschleunigen, das klingt metallisch.
