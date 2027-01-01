"""Tonspur fuer ein Remotion-Reel: Stimme, Beat und Geraeusche mit der Mischung aus tools/reel_stimme.
Aufruf in ton_bauen.py im Videoordner: from ton import T, lade, ton; lade(); ton(gruppen, sfx=[(folie, T(folie, "Wort"), "mouse-click", 0.25)])
Vorher Beat holen (tools/reel_stimme/MUSIK.md) und audio_neu/ mit stimme.schneide() erzeugen. Ergebnis: ton.m4a"""
import os, subprocess, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "reel_stimme"))
from basis import T, film, lade

def gruppen_aus_film():
    """Untertitelgruppen aus film.tsx lesen, damit sie nur an einer Stelle stehen"""
    import re
    t = open("film.tsx", encoding="utf-8").read(); t = t[t.rindex("gruppen:{"):]
    return {int(a): [int(x) for x in b.split(",")] for a, b in re.findall(r"(\d+):\[([\d,]+)\]", t)}

def ton(gruppen=None, **kw):
    gruppen = gruppen or gruppen_aus_film()
    lade(); leer = lambda L: L
    F = film({i: leer for i in gruppen}, ["a"] * len(gruppen), gruppen, **kw)
    with tempfile.TemporaryDirectory() as d:
        v, m = os.path.join(d, "leer.mp4"), os.path.join(d, "mix.mp4")
        ff = ["ffmpeg", "-y", "-v", "error"]
        subprocess.run(ff + ["-f", "lavfi", "-i", "color=black:s=64x64:r=30", "-t", str(F.total), "-pix_fmt", "yuv420p", v], check=True)
        F.ton(video=v, out=m)
        subprocess.run(ff + ["-i", m, "-vn", "-c:a", "copy", "ton.m4a"], check=True)
