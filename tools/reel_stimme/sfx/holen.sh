#!/bin/bash
# Laedt die CC0-Sounds von Remotion. Braucht Netzzugriff auf remotion.media.
# Nur Sounds eintragen, deren Seite auf remotion.dev/docs/sfx "Creative Commons 0" nennt (siehe LIZENZEN.md).
cd "$(dirname "$0")" || exit 1
fehler=0
for s in whoosh whip page-turn switch mouse-click shutter-modern; do
  if curl -fsS -m 60 -o "$s.tmp" "https://remotion.media/$s.wav" && ffprobe -v error "$s.tmp"; then mv "$s.tmp" "$s.wav"; echo "ok $s"
  else rm -f "$s.tmp"; echo "FEHLT $s"; fehler=1; fi
done
exit $fehler
