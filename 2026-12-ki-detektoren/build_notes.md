# Build-Notes ki-detektoren
Dauer: 72,9 s (sum DUR aus aud.txt; Video 72,77 s, 1080x1920, 30 fps, h264 + AAC). Liegt ueber dem Zielkorridor 45 bis 70 s, weil die Stimme fertig ist.
Geprueft: Stills aller 10 Folien (3 bis 7 Zeitpunkte), Frames des fertigen Reels bei 1/15/30/50/65 s sowie mitten in jedem Zoom (Folie 4, 7, 9), cover.png = Frame bei 0,4 s.
Aenderungen: Kicker Folie 4 "25 UND 9 PROZENT" (chrome.py, Bild 25 %, 9 %, 60 %+, 14). Schild Folie 7 "Landeszentrum BW". Letzte Folie "Und bei dir?".
Zoom: Kopf-/Fusszeile (Kicker, Logo, Handle) wird nach dem Zoom fest ueber das Bild gelegt, daher keine vergroesserten Footer-Fragmente; Rand per BORDER_REPLICATE. Zoomfenster so gewaehlt, dass Beschriftungen ganz im Bild bleiben.
Schwaechen: Dauer 72,9 s; Folien 3, 7 und 10 wirken bei 1.0 etwas luftig; Folie 6 Werkzeug-Symbole klein; Folie 7 Schild vor dem Zoom klein; kein Test auf echtem Handy.
